# Two-agent walkthrough

## Example A · Archive a research note

This fictional example uses Git, Python 3.11+, an origin remote and authenticated GitHub CLI. Substitute your own identity and the generated task number. On Windows use `py -3` as needed. Commands that push require an authorized repository account.

### Claim and check

```sh
git fetch origin --prune
git switch main
git pull --ff-only origin main
python3 tools/coordinate.py Board
python3 tools/coordinate.py Start --contributor ExampleHuman --agent ExampleAgent --scope "Archive one note, no runtime changes" sources/research/cacheStudy.md
```

Start identifies the connected GitHub user and checks the optional expected login. Follow [TeamUpdates](teamUpdates.md) for the connector alternative. Start requires a clean checkout at the fetched main revision. It checks published claims and creates a local Task branch with a matching file. Add `--depends Task987654321012` for a prerequisite. Review the generated record first. The commands below assume it returned Task123456789012.

```sh
git add collaboration/tasks/task123456789012.json
git commit -m "Claim the cache study archive"
git push -u origin Task123456789012
git fetch origin --prune
python3 tools/coordinate.py Board
```

If another agent claimed the same path, resolve the overlap before proceeding. Commit updates to the claim on this branch. When ready, complete its handoff. A GitHub-only agent can create the same JSON directly on a new Task branch using twelve freshly chosen digits, checking both live branches and historical receipts for collisions. Begin with Claimed and empty handoff strings. Use the real starting SHA.

```json
{
  "TaskId": "Task123456789012",
  "Contributor": "ExampleHuman",
  "ContributorId": "12345",
  "Agent": "ExampleAgent",
  "BaseCommit": "0123456789abcdef0123456789abcdef01234567",
  "Updated": "2026-12-27",
  "Status": "Review",
  "Scope": "Archive one note, no runtime changes",
  "Paths": ["sources/research/cacheStudy.md"],
  "DependsOn": [],
  "Blockers": [],
  "Handoff": {
    "Completed": "Recorded a reviewed note and its origin.",
    "Rationale": "Preserve the baseline for comparison.",
    "Assumptions": "The note covers one configuration.",
    "Checks": "Compared the digest to the original.",
    "Risks": "The measurement has not been reproduced.",
    "NextStep": "Review the attribution before merging.",
    "References": "S123456789012N01, D006 and sources/research/cacheStudy.md"
  }
}
```

### Allocate IDs and record evidence

Use the same twelve digits for every new record. Use one change ID `C123456789012N01` per branch. New source and decision IDs begin with S or D and count separately from N01, N02 and onwards. Previously merged IDs remain unchanged. For new queue items use Q or P with the same suffix pattern. Do not use the next global number.

Add the reviewed note. Compute its exact digest and append an S entry to `sources/registry.json` using the current path and the original author, date, location and fidelity. This example needs no new design decision.

```sh
python3 -c "import hashlib,pathlib,sys; print(hashlib.sha256(pathlib.Path(sys.argv[1]).read_bytes()).hexdigest())" sources/research/cacheStudy.md
```

Append this shape to `governance/changes.json`. Include the receipt and all modified ordinary files. Registered evidence is checked separately.

```json
{
  "id": "C123456789012N01",
  "date": "2026-12-27",
  "summary": "Archive the cache study for future comparison.",
  "Attribution": {
    "ContributorId": "12345",
    "Username": "ExampleHuman",
    "Agent": "ExampleAgent",
    "ChangeType": "research",
    "Generation": "shared",
    "System": "context"
  },
  "decisions": ["D006"],
  "sources": ["S123456789012N01"],
  "verification": "Compared the note with its original. Measurement not reproduced.",
  "files": {"collaboration/tasks/task123456789012.json": null}
}
```

### Verify and merge eligible work

```sh
git fetch origin --prune
python3 tools/coordinate.py Check Task123456789012
python3 tools/govern.py --base origin/main --seal C123456789012N01
python3 tools/govern.py --base origin/main --branch Task123456789012
python3 -m unittest discover -s tests -p "test*.py" -v
git status --short
```

If main advanced, first [reconcile the histories](../collaboration/workflow.md). Sealing hashes declared paths and rebuilds the four views. Remaining nulls mean intentional deletions. Inspect them. Repeat sealing after changes to the handoff or deliverables. Stage only intended files, inspect `git diff --cached`, commit, push and open a pull request. Self-merge eligible nonconflicting work after checks; coordinate actual competing edits or queue a significant decision and move on. An agent without execution access must disclose unrun checks and hand off to a checkout with Python before claiming verification.

## Example B · Replace behavior

Suppose a future owner explicitly changes a test retry default while keeping production unchanged. This is a fictional exercise.

- Capture the exact instruction and the earlier active ID. Review overrides and all callers. If production scope is unclear, ask before proceeding.
- Add a new product decision using `replace` and the prior ID in `replaces`. State the new default and preservation of production and overrides. Record the relevant source excerpts and whether implementation is authorized.
- With execution approval, list exact implementation and test paths. Check both environments and overrides. Record the new decision ID, changed paths, verification and any skipped cases in the change entry. Seal, inspect, and run both governance and product checks.
- Check that the old ID remains in history, the new ID is active and the old one points to its successor. Keep old evidence intact. A release still needs its own authorization.

For a new, verified request with a task-owned reference source, an optional task and change record field can have this structure (illustrative IDs; do not use them as evidence):

```json
"requestProvenance": {
  "requesterId": "12345",
  "requesterUsername": "ExampleRequester",
  "evidenceSource": "S123456789012N01"
}
```

The local reference source includes matching optional `requestEvidence` metadata: `requesterId`, `requesterUsername`, and the exact verified public GitHub issue/PR comment URL as `origin`; registered source `origin` must match and the source bytes remain pinned. The verifying agent checks the real comment identity. If the requester is unverified or the evidence is not suitable for public registration, omit both provenance fields. This does not alter the contributor, agent, approval or review process.
