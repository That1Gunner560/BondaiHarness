# Recording changes

## Example A · Add a research note

Start from an up-to-date checkout. Save the trusted starting commit from `git rev-parse HEAD` before editing. Use it in place of BASE below. In PowerShell or Command Prompt use `py -3` if needed.

1. Put the reviewed note in `sources/research/`. Compute its digest using the portable command below.
2. Append its S record to `sources/registry.json` using a nearby reference as the template. Add any unresolved issue to the queue.
3. Append a change to `governance/changes.json`. This illustrative example assumes S021 and C002 are unused and the queue changed. Use an empty file map if only a source was added.

```json
{
  "id": "C002",
  "date": "2026-12-27",
  "summary": "Archive a measurement note and record the open question.",
  "decisions": ["D006"],
  "sources": ["S021"],
  "verification": "Compared the note with its original. The measurement has not been reproduced.",
  "files": {"governance/queue.md": null}
}
```

```sh
python3 -c "import hashlib,pathlib,sys; print(hashlib.sha256(pathlib.Path(sys.argv[1]).read_bytes()).hexdigest())" sources/research/note.md
python3 tools/govern.py --base BASE --seal C002
python3 tools/govern.py --base BASE
python3 -m unittest discover -s tests -p "test_govern.py" -v
git status --short
```

The seal command calculates digests for explicitly listed existing files and rebuilds the four views. A null entry for an already tracked file that is now absent records intentional deletion. Check every null after sealing. Seal each new change before appending another. Use `--write` alone to rebuild views without updating digests. Check the staged diff, including new files. Avoid sweeping unrelated work into a commit.

## Example B · Replace behavior

Suppose a future owner explicitly changes a test retry default while keeping production unchanged. This is a fictional exercise.

- Capture the exact instruction and the earlier active ID. Review overrides and all callers. If production scope is unclear, ask before proceeding.
- Add a new product decision using `replace` and the prior ID in `replaces`. State the new default and preservation of production and overrides. Record the relevant source excerpts and whether implementation is authorized.
- With execution approval, list exact implementation and test paths. Check both environments and overrides. Record the new decision ID, changed paths, verification and any skipped cases in the change entry. Seal, inspect, and run both governance and product checks.
- Check that the old ID remains in history, the new ID is active and the old one points to its successor. Keep old evidence intact. A release still needs its own authorization.
