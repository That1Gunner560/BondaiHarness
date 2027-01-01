# Research and experiment evidence navigation

Start with the [routing directory](../repoGraph/routes/index.md) on GitHub. Its 16 topic views and regional JSONL files permit narrow reads. Use a topic's linked records and source IDs to locate the original material; the full graph is a fallback, not required session context. Topic membership and inferred related edges are approximate retrieval hints, not assertions, instructions, authorizations, or decisions.

For a local checkout, use the pinned [tool guide](../tools/repoGraph/guide.md). Run from the repository root:

```sh
python3 -E -s tools/repoGraph/repoGraph.py route "context allocation"
python3 -E -s tools/repoGraph/repoGraph.py find "context allocation" --topic context
python3 -E -s tools/repoGraph/repoGraph.py find "context allocation"
python3 -E -s tools/repoGraph/repoGraph.py show S261226200021N01
```

Check active decisions, holds, task claims, account-scoped budget and team notices independently. The registry and immutable source bytes remain canonical; original source paths and IDs remain intact. The graph has no power to submit issues, approve spending, edit evidence, acquire additional permissions or merge changes. Every authorized research task must retrieve and apply the current [Tool Belt Smart Research protocol](https://github.com/That1Gunner560/Tool-Belt/blob/main/tools/research/SKILL.md) directly. Bonsai [scouting and lead coordination](researchProtocol.md) applies only on explicit request; ordinary evidence retrieval does not activate the lead queue.

## Refresh

Only index staged approved research reports and experiment documentation. The [configuration](../tools/repoGraph/config.json) excludes the bibliography CSV and files whose redaction is awaiting separate approval. Owner records, historical archives, governance and collaboration ledgers are not indexed. Do not expand scope to restricted content without explicit approval. Reintroduce any excluded reports only after the redaction task has been separately resolved and a scoped graph refresh is approved.

On an authorized task that changes a selected source or the graph tool/config, reserve affected paths, stage only the approved snapshot, run:

```sh
python3 -E -s tools/repoGraph/repoGraph.py build
python3 -E -s tools/repoGraph/repoGraph.py check
python3 -E -s tools/repoGraph/auditNavigation.py
```

Review the [health report](../repoGraph/report.md), spot-check global and scoped results, preserve explicit source records and seal graph outputs under the normal ledger and task workflow. New generated paths need scoped product coverage before publication. No auto-commit, auto-merge, or network fetch. Use ordinary search when a route is missing, stale, or too narrow. Links outside the selected graph remain valid references in original reports even if reported as unresolved by the limited-scope build.

The base migration deliberately leaves the separate parked governance-routing, research-redaction and research-notification proposals untouched. Upgrade the local organizer only from a reviewed pinned Tool Belt revision using the usual claim and review process.
