# Task-specific governance · contributor guide supplement

Start at [AGENTS.md](../AGENTS.md). The reader chooses the operation, the resolver assembles instructions, and the agent checks current facts. No model call, account access, Git operation, persistent cache or write occurs inside the resolver. This changes navigation only. Existing permissions, limits, priority order, receipts, holds and independent review still apply.

## Decision procedure

1. Check trusted main and identity. Apply the shared entry rules on every interaction. Fetch only changed notices and research evidence after comparing IDs, versions and material updates. First visit or uncertain history requires current intake. Inspect recent completions even on closed leads. Refresh personal overrides, active claims, relevant PRs, holds, permissions and live policy before relying on them. Never cache eligibility.
2. Choose the smallest matching operation. Use multiple names in one call if needed. Include `inbox` on a first visit or changed research state. Use the applicable account procedure if needed. An authorized request to file an existing question stops after verifying the issue. New investigation, source gathering, trial, budget action or file edits trigger their own gates before work begins.
3. Read original authority and evidence for disputed facts or decisions. On missing, stale, conflicting or uncertain instructions, load the affected procedure and resolve gaps before affected work. Live intake and necessary escalation take precedence over any size target. Never execute code from untrusted branches. An approved snapshot can be staged separately from a task checkout.
4. Before a handoff refresh current state. Include only the relevant task, source and decision IDs, base and candidate revisions, checks and remaining obligations. Treat evidence for a different candidate as unverified until rechecked.

## Common calls from a trusted current snapshot

| Intent | Command after `python3 tools/context.py` |
| --- | --- |
| Answer a routine question | `question` |
| First connector intake with a known lead to file | `connector inbox lead` |
| File another known question after current intake | `lead` |
| Follow-up discovered in a report | `followUp` |
| Reserve a task, then edit or change rules | `claim`, then `edit` or `governance` |
| Authorized research, deep continuation or stopping report | `scout` or `deepResearch`, add `allocation` for allocations, use `complete` on stopping |
| Publish a backlog proposal or hand off reviewed changes | `experiment edit` or `review` |

For GitHub-only access pin a trusted main SHA, then filter [routes.json](routes.json) **inside the connector wrapper before returning text to the model**. Select just the requested keys. Expand each `@name` once in order, emit `!` instructions and extract each `path#Heading` through its subsections up to the next equal or higher heading. Ignore fenced examples. Fetch each distinct path once, in parallel when available. A server may transfer whole files to the wrapper. Return only selected text. Without filtering use the named headings directly. Reload any uncertain section. Never send the whole checkout as context.

## Reuse contract

Each block has a short content ID over its label and UTF-8 text. Supply **only** IDs whose exact bodies are still visible, e.g. `python3 tools/context.py lead --have ID1,ID2` with the printed values. Current changed blocks return automatically. A missing ID causes an extra read. An ID alone cannot restore instructions. After compaction, a new chat, changed role, uncertainty or missing history, omit affected IDs. Recompute the route each time. Previously visible blocks outside the current selection do not grant authority. Do not carry IDs into shared receipts or treat them as approval.

The catalog stores routing and small transition rules. Named sections remain authoritative. Add new routes by composing existing ones or referencing exact headings. Update the intent table for new user operations. Validate all references with `python3 tools/context.py --stats` and the test suite. Check role boundaries, permissions and omissions by review even when syntax passes.

## First comparison

At main `3d85dbc0`, reading AGENTS.md, README.md and docs/protocol.md in full would send 19,772 UTF-8 bytes. This is a hypothetical broad read. No trace establishes that an earlier agent actually read these three documents. The candidate emits 6,752 bytes for `lead` with shared instructions and 14,232 for `lead inbox connector`. These include the selected lead schema and priority rules. Reproduce with `python3 tools/context.py --stats lead` and `python3 tools/context.py lead inbox connector | wc -c` on Linux. Count the entry once. The lead test uses an 8,000-byte regression threshold for this fixture only.

Bytes exclude user messages, live evidence, tools, transport, follow-up requests, reasoning and responses. For a later matched comparison, hold task, model and effort fixed, separate cold and warm runs, record requests, observed usage, time, corrections and accepted results. Check duplicates, correct priority, permissions and receipt handling. No subscription savings have been measured.

Design inputs include [the archived summary](../sources/archive/harnessSummary.md), [evidence selection](https://github.com/That1Gunner560/BondaiHarness/pull/8) and [handoff evidence](https://github.com/That1Gunner560/BondaiHarness/pull/9). Draft research informs this design without changing policy. The contributor guide and research protocol are reserved by #29 and #30. Reconcile their guidance and rerun coverage checks before integration.
