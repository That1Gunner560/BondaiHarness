# Governance protocol

**Agents:** Start with [AGENTS.md](../AGENTS.md). Choose the current task and read only its required sections. For example, use `python3 tools/context.py lead` to file an existing question. [Routing guide](../docs/contextRouting.md) includes the GitHub-only path. Stop here for routine tasks.

This is Bonsai's operating procedure for implementing the [infrastructure request](../sources/owner/infrastructureRequest20261226.txt). The initial outcomes and [collaboration request](../sources/owner/collaborationRequest.txt) come from the owner. File names, checks and workflow are engineering choices. DQ's [documentation protocol](https://github.com/That1Gunner560/dqBetterContact/blob/ee69a8aa69b29cf2f9bb2f241436c943f33d2e9a/docs/governance/documentationProtocol.md) and related references S002–S006 supplied the model. DQ decisions, release pins and product rules do not apply here.

## Establish authority

| Question | Evidence to use |
| --- | --- |
| What behavior was approved? | Exact owner wording and the decision's scope, including exclusions and exceptions. |
| Can it be implemented? | Explicit work authorization covering this action. Design approval alone leaves execution pending. |
| What exists? | Actual working files and the dated change record. |
| What works? | Results from specified checks on an identified revision, including failures and skips. |
| What shipped? | Separate owner release approval for a specific Git commit, verified against an independently retained SHA. |

A proposal may be recorded immediately. Approval, implementation, verification and release can happen on different dates. Record each transition separately. Keep any explicit owner hold in the queue and stop only affected work until its stated conditions are met. A newer statement resolves a conflict only when its scope is clear. Log both sources and the resolution. An unresolved conflict blocks that part of the change.

## Capture evidence once

Use [the register](../sources/registry.json) for immutable originals. Append a unique S ID, kind, title, path, origin and SHA-256 of the exact stored bytes. For an external link use HTTPS and a null digest, pinning the version when possible. Record the date, speaker, location, whether complete or excerpted, and any redaction. Record received names in the registry and keep the original bytes under lowerCamelCase paths. Corrections get new IDs with a link back. Keep secrets and sensitive raw logs outside the repository. Supply a sanitized excerpt and disclose omissions. Historical references and bibliographies may contain obsolete claims.

For one clear answer, capture the owner text directly. For a broad design review, map affected subsystems, failure modes, tradeoffs and interactions. Issue numbered questions separately from owner answers. Preserve both immutable files and record an outcome per question, including unanswered items and follow-ups. For assent to an assistant suggestion, capture the exact recommendation under kind `recommendation` and the exact reply under `owner`. Cite both in the decision. An ambiguous “yes” with multiple candidates stays unresolved. A summary cannot serve as original evidence.

## Append decisions

Use [decisions.json](../governance/decisions.json) in append order. Every record has a permanent D ID, ISO date, area, permission, action, readable title, scoped requirement, exact source excerpts, predecessor IDs, required files and check paths. Give each independently changeable obligation its own ID. Quote one or more exact lines or substrings. Include enough context to make exceptions visible. Use the full linked source for review.

- **adopt** introduces a requirement. Use an empty predecessor list.
- **replace** identifies all affected active predecessors. Carry forward every surviving condition and regression obligation. Use separate decisions for unrelated scope.
- **retire** records explicit removal with rationale and affected predecessors. Clear its required files and checks. Review remaining dependencies and preserve archival evidence.

Use `design` for design-only approval. Use `implementation` when execution is expressly requested. Keep a design-only record when implementation arrives separately and link the later authority to it in the requirement text. Capture permission changes explicitly. Product implementation requires exact deliverable and test paths. New implementation work should supply those files together with its mapping. If approval predates the files, record the approved behavior as design, preserve the work authorization in the source and queue, and add the implementation mapping on delivery. Never create placeholder code to satisfy coverage.

[approved.json](../approved.json) contains the complete history, active IDs, supersession links and latest file-to-decision references. Use history filtered by active IDs for current scope. [approved.md](../approved.md) renders the same decisions. The queue may contain new context, unresolved questions and holds. Check it before executing.

## Record delivery and detect drift

Append one task-scoped C record in [changes.json](../governance/changes.json) for each completed task. Give the date, concise outcome, relevant D IDs, new or relevant S IDs, verification and exact file map. Distinguish tests authored, tests run, failures and owner acceptance. Record commands, environment, results and remaining uncertainty. Cite the tested revision or candidate file digests. A research-only addition can cite D006 for archival work. It cannot create product authority.

The map covers files added, modified or intentionally deleted. Exclude the three input ledgers, four derived views and registered evidence files. The validator checks the latest recorded digest for every other tracked or nonignored file. New product paths must have an active implementation mapping. Special paths for governance code, workflow, root documents and Markdown under docs, collaboration, governance and .github receive structural checks. Review their contents separately. Review removals against active obligations even when a path moves.

For each product change, test the intended outcome, at least one excluded behavior, affected neighbors and retained prior behavior. Review the whole diff against mapped scope in both directions. Every requirement needs evidence or an explicit gap. Every new behavior needs authority. Keep independent grading material outside the worker's visible checkout when evaluation integrity depends on it.

## Team notices

The [contributor guide](../contributorGuide.md) explains the current rules. The [team updates](../changeLog.md#team-updates) section is generated from the append-only change ledger. Publish a notice for every convention change and any material action, hold, release, migration or compatibility change people need to know about. Routine implementation details belong in the ordinary changelog. Review impact explicitly. The checker requires a notice for edits to core instruction files. It cannot detect the meaning of every change.

Add the Notice field shown below to the applicable C record in `governance/changes.json`, then seal as usual. This example is fictional.

```json
{
  "Notice": {
    "WhatChanged": "The minimum Python version is changing next month.",
    "Why": "An upcoming test dependency needs the new interpreter.",
    "Action": "Check your local version before the next upgrade."
  }
}
```

Use concise, standalone text. Include who is affected, dates and a concrete next step where relevant. The change ID identifies the notice. Correct or revoke earlier notices with a new entry referencing the old ID. Preserve old entries. Only merged notices on main count. Use ledger order, since multiple tasks may land on the same date.

### Delivery procedure

Follow [TeamUpdates](teamUpdates.md) for account identification, registration, delivery, acknowledgment, conflict recovery and private fallback. Use exact C IDs on the separate Notifications branch. A user can miss an older item while receiving a newer one. Keep acknowledgments separate from the approval ledger. Treat remote receipts as visible to repository readers and never as authorization.

### Attribution

Include ContributorId, Username, Agent, ChangeType, Generation and System in each new change's Attribution object. See the [example](examples.md). Use the numeric ID as a string. The submitting account and agent must match the task record. GitHub Actions compares the ID and login with the PR opener. Classifications use lowerCamelCase. Cite any additional contributors and the work they did in the handoff. The registry on main defines role policy. Enrollment on Notifications cannot change that policy.

## Review and recover

Use [the worked procedure](examples.md) against a trusted base. Preserve previous array entries, source bytes and prior IDs. Compare before merging, especially after rebases. Inspect changes to the checker, workflow, test selection, ignore rules and permissions directly. A failed check calls for restoring missing work or recording an authorized change. Never reset history to obtain a pass. For accidental edits restore only affected paths from a verified revision, preserve unrelated work and log the correction.

The validator cannot authenticate a speaker, infer the intent of a quote, detect every invented behavior inside an authorized file or prove test quality. Content review and behavioral tests remain essential. A local check cannot prevent a direct push. For enforced review use a protected branch with required checks and separate review of governance changes where available. Verify a release pin against an independent owner record before calling it canonical. If a source or revision cannot be checked, report the gap.
