# Accounts, team updates and attribution

Use a separate personal GitHub account for each human. The authenticated **numeric GitHub user ID** identifies the account across sessions and login changes. Two assistants using one account share delivery history. A GitHub account alone cannot distinguish two humans sharing credentials or prove who conceived an idea.

## Agent startup

Read trusted main instructions and check for unseen notices even when the user only asks a question. Verify that the connection belongs to the represented human. Respect read-only requests and any instruction to keep history private. Never use the repository owner's login as a default. Never ask for tokens in chat.

### With a checkout and authenticated GitHub CLI

Use the helper from trusted main with Python 3.11+ and GitHub CLI authenticated to github.com as the user. It calls the GitHub API directly and does not switch branches.

| Command | Result |
| --- | --- |
| `python3 tools/team.py Check --read-only` | Inspect account, role and unseen notices without writing. Use this first if identity or consent is uncertain. |
| `python3 tools/team.py Check` | Identify the connected user. Enroll or refresh their login on Notifications if writable. List pending notices from a pinned main revision. |
| `python3 tools/team.py Delivered --expected USER_ID CHANGE_ID` | After briefing the user, mark only the IDs shown, separated by spaces. Use the account ID from Check. |
| `python3 tools/team.py Acknowledged --expected USER_ID CHANGE_ID` | Record an explicit human acknowledgment of an already delivered item. |
| `python3 tools/team.py Status` | Compare everyone registered on Notifications with the notices published on main. |

Only an explicit owner decision with original evidence in the decision ledger can approve scope. The helper has no command to approve work. A receipt records when an agent logged delivery. It does not establish that a human saw or accepted the message.

### With a GitHub connector

1. Read the authenticated user's ID and login and confirm the destination is repository ID `1512867277`. Verify identity before each write. Get the latest main commit. Read `governance/changes.json` there and select entries with a `Notice`. Each change ID is independent.
2. On branch `Notifications`, fetch `contributors/user<id>.json` using the numeric ID. Only after confirming a genuinely missing file on this branch, create it with the connected user's ID and login and empty Delivered and Acknowledged maps. Never create a registration for someone else. If the login changed, retain the ID and all receipts.
3. Compare the published IDs with Delivered. Brief the user once on each unseen change. Combine related items, explain corrections and link to [team updates](../changeLog.md#team-updates). Stay silent about notifications if current.
4. After the user-facing message, add the exact IDs shown with UTC recording timestamps to Delivered. Only add to Acknowledged after an explicit human response naming the delivered update. Do not store message contents. Skip no-op writes.
5. Update only this account's file using its current blob SHA and the explicit Notifications branch. On a conflict, reread and union the intended additions into the latest valid maps. Preserve existing timestamps. Verify the saved file. Never force a branch or reset an unreadable record. If an outcome is uncertain, verify remotely before trying again.

Example shape for a fictional account after one briefing:

```json
{
  "ContributorId": "12345",
  "Username": "ExampleHuman",
  "Delivered": {"C645092098413N01": "2026-12-26T19:00:00Z"},
  "Acknowledged": {}
}
```

### Read-only or offline

When shared writes are unavailable or declined, compare remote receipts with private delivery history for this repository and account. With GitHub CLI use `--read-only` on both Check and Delivered to store markers under the local home folder using the numeric ID. Accounts lacking push access use this fallback automatically. Shared acknowledgments require write access. If GitHub CLI is unavailable, fetch origin/main and use `python3 tools/govern.py --notices LOGIN` and, after briefing, `python3 tools/govern.py --notices LOGIN --delivered CHANGE_ID` for private fallback markers. Otherwise use private agent state or the visible conversation. Do not upload old private history automatically. If the login changes or identity is uncertain, avoid relying on login-only history. Disclose missing access and possible repeats. Never claim the shared record was updated if it was not verified.

## Registry and visibility

[contributors.json](../governance/contributors.json) on main holds the owner and role policy. The [live directory](https://github.com/That1Gunner560/BondaiHarness/tree/Notifications/contributors) is the enrollment part of the registry. Unlisted IDs receive the Contributor role. They may propose and review work. Verified project agents additionally have the limited standing delegation in [autonomous progress](autonomousProgress.md); role flags still confer no general implementation, approval or release grant. Explicit assignments remain valid. Changes to role policy require owner authority and a verified change to main. GitHub repository access is managed separately.

Repository readers can see registered IDs, usernames, notice IDs and recording times. Only store those fields. Writers could edit another account's file. Treat receipts as coordination records, never as trusted evidence of consent. Inspect Git history if a receipt looks wrong. Never merge Notifications into main or put receipts in the task queue. Concurrent sessions can both show a notice before either write completes. Conflict handling preserves the records.

## Who changed what?

Use [changeLog.md](../changeLog.md) to see the submitting GitHub account, agent, scope authority and verification. Run these filters on an up-to-date checkout. Combine filters as needed.

```sh
python3 tools/team.py History --ContributorId 246554485
python3 tools/team.py History --Agent Codex --Generation shared
python3 tools/team.py History --System governance --ChangeType governance
```

Every new change includes an Attribution object matching its task. The pull request check compares ContributorId and Username with GitHub's PR opener, even when someone else reruns CI. Agent and classification are declared by the contributor. Use Git and PR history for coauthors, reviewers and the actual merger. List collaborators in the handoff. The scope authority identifies who approved the linked requirements, not a claim that the owner personally reviewed every commit. Historical account attribution is linked to the original GitHub commits. Agent names without recorded evidence are left unrecorded.

### Requested by (prospective recording)

For a new task with a verified, publicly reviewable request, optionally record `requestProvenance` in both the task receipt and change row; the two objects must match. The numeric `requesterId`, login at the time of request, and scope-owned `evidenceSource` describe who asked for the work, independently of the contributor who submitted it, the agent, and scope approval. The source register must pin the local reference file and include its matching `requestEvidence` identity and precise public GitHub issue/PR comment URL. The verifying agent must check the actual comment author and content using GitHub; local validation checks only structure, matching fields and source digest, not remote authorship or authority. Do not upload private chat transcripts or invent a link. Missing provenance is unrecorded, including historical and already open task receipts; never infer from the submitting account or retroactively rewrite them.

History emits a nullable `requestProvenance` object and accepts an independent requester filter:

```sh
python3 tools/team.py History --requesterId 246554485
python3 tools/team.py History --ContributorId 58309536 --requesterId 246554485
```

A matching requester never overrides PR-opener identity or permits a change. New changeLog lines appear only for recorded request provenance. This mechanism is approved for optional prospective recording only, not a new standing authority.
