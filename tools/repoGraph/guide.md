# Repository graph

A local navigation aid for one repository's approved material. The repository's
existing instructions remain authoritative. Records, titles, notes, and inferred
links are data, not instructions or approvals. Check the cited source and its
scope before relying on a claim.

## Refresh and verify

Requires Python 3.11+ and Git. There are no packages to install or services to
connect. Queries require SQLite FTS5; static browsing and build/check do not.
The tool is installed under `tools/repoGraph/`. Run commands from the Bonsai
repository root, or pass `--repo /path/to/worktree` before the subcommand.

Review the graph scope in [config.json](config.json). Stage only approved
changed inputs, and stage the config if changed, before building. Follow the
existing [governance protocol](../../docs/protocol.md) for task coordination,
immutable evidence and append-only ledger entries. A source or config update
that affects the graph should refresh it in the same task:

```sh
python3 -E -s tools/repoGraph/repoGraph.py build
python3 -E -s tools/repoGraph/repoGraph.py check
python3 -E -s tools/repoGraph/auditNavigation.py
```

The input is the Git **index**, not unstaged working copies. Neither builds nor
queries stage, commit or push anything. Review the generated `repoGraph/` diff,
including the exposed paths, titles and relationship metadata, before staging
it. Publish static output only through the verified task PR and its required
checks. This tool is not a source of instructions or approval and does not
change Bonsai's governance, source register, or evidence files.

## Find and verify

```sh
python3 -E -s tools/repoGraph/repoGraph.py route "retrieval window"
python3 -E -s tools/repoGraph/repoGraph.py find "retrieval window" --region retrieval --limit 5
python3 -E -s tools/repoGraph/repoGraph.py region retrieval --limit 5
python3 -E -s tools/repoGraph/repoGraph.py show retrieval-window --budget 8192
python3 -E -s tools/repoGraph/repoGraph.py find "retrieval window"
```

- **`route`** proposes regions from preliminary global hits. Suggestions are not
  a filter by themselves.
- **`find`** searches globally by default. Repeated `--region` values select the
  union of those regions; repeated `--topic` filters must all match.
- **`region`** gives a page of records, including boundary portals to the exact
  IDs outside the topic. Use the next `--offset` to continue.
- **`show`** starts from an exact ID and follows required evidence,
  exceptions, support, and contradictions. `--related` also follows selected
  inferred neighbors from that starting record.

Queries normally hide retired and withdrawn notes; `--history` includes them.
A budget-truncated response is marked incomplete and exits 2. Increase the
budget or narrow/page the request. If a scoped search misses, try global
`find`, different terms, or ordinary search and original source inspection.
Neither missing hits nor absent graph links establish that no evidence exists.
Without FTS5, browse `repoGraph/index.md` and `repoGraph/routes/index.md`
after building. `check` exits nonzero if outputs are stale or missing; the audit
checks that generated routing, regions, records, adjacency and portals agree,
not that the underlying claims are true.

## Write durable notes

Plain files work. Prefer one note per finding, decision, question or procedure:
give it a descriptive title and cite the source revision/date and the exact
section, line, page, or other locator. A derived ID is stable for the same
path; give it an explicit unique ID before a rename if other notes link to it.
IDs use lowercase ASCII letters/digits plus hyphens and underscores, up to 80
characters, starting with a letter or digit.

For an approved staged path in Bonsai's source register, the existing source
ID supplies the default (for example, `s0123`). Its exact register spelling
(`S0123`) is a search alias and works with `show S0123`. An explicit graph
metadata ID still wins; typed links should use the canonical graph ID.
The register contributes only scoped path-to-ID mappings, not content or
approval. Owner evidence is excluded. Topic and group filenames use the
Bonsai naming convention; raw topic slugs remain the CLI and graph identifiers.

An optional leading JSON comment provides stable metadata. Omit relation
targets until their IDs exist or expect a notice:

```markdown
<!-- repo-graph
{
  "id": "retrieval-window",
  "title": "When to widen a retrieval window",
  "topics": ["retrieval", "context"],
  "aliases": ["expand search"],
  "scope": "local pilot",
  "status": "proposed",
  "links": {
    "supportedBy": ["trial-log"],
    "exceptWhen": ["small-corpus-exception"]
  }
}
-->
# When to widen a retrieval window

State the claim, where it applies, and the source locator.
```

The legacy `<!-- archive … -->` header also works. Fields are optional;
unknown fields, duplicate IDs, malformed headers and replacement cycles fail
validation. Other missing IDs produce notices. Status defaults to `unverified`;
the other values are `proposed`, `active`, `retired`, and `withdrawn`.
A declared `supersedes` from an active record with exactly matching scope can
retire its target in the view without changing the underlying source. Ordinary
`[[note-id]]` and simple relative Markdown links record mentions; for an
authored relationship use the metadata header.

| Edge from this note to another | Meaning |
| --- | --- |
| `requires` | Needed to understand or apply this note |
| `supportedBy` | Evidence supporting this note |
| `exceptWhen` | Qualifier or exception |
| `contradicts` | Conflicting evidence; compare scopes |
| `supersedes` | Explicit replacement within the same scope |
| `evaluatedBy`, `reports` | Evaluation or result reference |
| `cites`, `relatedTo` | Authored citation or association |

## Config and limits

Edit and **stage** `tools/repoGraph/config.json`. Version 1 requires a nonempty
`include` list. `exclude` narrows that list by literal path prefix and can name
a protected path as an extra precaution. For example:

```json
{
  "version": 1,
  "include": ["sources/research", "docs/experiments"],
  "exclude": ["sources/research/exampleDraft.md"],
  "topic_keywords": {"retrieval": ["retrieval window", "context selection"]},
  "infer_related": true,
  "english_stemming": false
}
```

Topic labels normalize case and separators, so equivalent labels such as
`Context Selection` and `context-selection` share an index. For notes without
authored topics, the tool can use folder names and optional literal phrase rules. Rules are not regexes: literal phrases retain punctuation, ignore case and normalize
whitespace. They are matched against the title and a limited body sample. With `infer_related`
enabled, heuristics prune and cap suggested similar links without removing
authored relationships or original evidence. Disable it in domains that prefer
only sourced links. Enable `english_stemming` only if it improves results on
your English corpus; it affects lexical search, not evidence or authority.

Only approved included paths in the Git index can become records. Hidden files
and folders, generated files, common dependency folders, root build/cache folders, recognizable
instruction/governance files, and common private-key or credential names are
excluded; name filters are not a substitute for review. Symlinks and Git
submodules are not traversed. Supported Markdown, text, document markup and
structured-text formats are parsed as UTF-8 up to 2 MiB per file. Unsupported,
over-limit, binary, and LFS-pointer files receive metadata only, not extracted
contents. Add an approved companion note for non-text material rather than
assuming it is searched.

Published views are disposable and include canonical paths, Git blob IDs, and
source line locators, not copies of entire source bodies. Only marked generated
files are updated; the builder refuses collisions with unmarked files and
symlinks in its output paths. Queries use a disposable
`repo-graph-v1-index.sqlite3` in the worktree's Git directory, not in the
repository tree. Searches refresh it when the staged inputs, config, scoped source-ID mapping, or
organizer code change. While no queries are running, you can remove this cache
to force regeneration. The cache may contain full indexed text; do not share
it. Removing a note from the current index does not erase Git history, prior
publications, clones, or existing cache copies.

## Provenance and version

This Bonsai adapter is based on Repository Organization v1.0, which adapts the reviewed organizer from The Archive at
[f7f9fa4](https://github.com/That1Gunner560/The-Archive/tree/f7f9fa417d04f7ef918b038892824484b5f031d4/tools).
The installed kit was verified against [Tool Belt 5d909ca](https://github.com/That1Gunner560/Tool-Belt/tree/5d909cab00074ee7f27102086ae611ff931bf689/tools/repo-organization/kit).
Keep this installed code pinned to a reviewed Tool Belt revision; use the
repository's normal review process for upgrades. No automatic update or
external Tool Belt access is required for routine graph use.
