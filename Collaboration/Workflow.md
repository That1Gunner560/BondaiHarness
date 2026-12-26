# Collaboration workflow

## Authority and review

The repository owner is **That1Gunner560**. No separate delegation has been recorded. Both contributors may propose work, inspect evidence, review one another and pursue authorized assignments. Each agent identifies the human it represents. A task claim, review or GitHub write permission cannot grant design authority.

Keep final design, removal, governance and release decisions with the owner until a recorded delegation specifies who, which scope and when. Capture disagreements and competing evidence in the queue. Pause only the disputed scope. Ask the owner to resolve it and retain the outcome. AI recommendations require explicit human adoption. See [Protocol](../Docs/Protocol.md).

## Reserve work

Follow [TeamUpdates](../Docs/TeamUpdates.md) to establish the connected account. Start discovers the login and ContributorId using GitHub CLI. A connector-only agent fills them from the authenticated GitHub account. Keep the submitting account, agent and any additional collaborators clear in the handoff. Use the matching Attribution fields in the change entry. Shared notice receipts never reserve files or confer authority.

1. From a clean, current main, fetch all origin branches, run the [board](TaskRegister.md) and inspect open PRs. Include shared interfaces and test fixtures in impact review.
2. Run [Start](../Docs/Examples.md) with exact files. It creates a local branch and claim without publishing. Commit just the claim and push that branch with normal Git access. Refresh and check for overlaps before editing. A GitHub-only agent can make the equivalent branch and claim using the example schema.
3. Scope includes every edited or deleted path and new source file. Omit the three append-only ledgers, four generated views and the task's own receipt. These are reconciled separately. When scope expands, update the claim, publish it and rescan first. Coordinate cross-file interface changes even when paths differ.
4. For a collision, pause the common paths. Compare ownership, assign one writer, split the work or record a dependency. Publish the revised claims, then rescan. Never take over a stale task unilaterally. For a transfer, record the old and new operators, acceptance and starting commit in the handoff or PR. Keep the task ID and original base.

## Handoff and review

Update the branch receipt before changing agents or pausing. Record Completed, Rationale, Assumptions, Checks (commands, results and skips), Risks, NextStep and References (paths, decision IDs and relevant commits). Use specific text such as “No runtime tests apply to this documentation change” for inapplicable items. Never include credentials or private reasoning. The receiver verifies the latest branch SHA, actual diff, evidence, holds and remaining tests independently.

Only submit for merge in Review status after dependencies land on main. Append one final C entry per task and retain intermediate commits in Git. A ready PR includes the receipt, source evidence, any authorized decisions, checks and generated views. Have the other contributor or agent review the diff and report findings. Human decisions still follow the authority rule above. The owner or a delegated integrator merges after resolving findings. After merge verify the commit on main, the receipt and the check result. Leave the merged receipt intact. Use a new task to correct it.

## Concurrent ledger edits

- Fetch immediately before review. If main advanced, merge the latest origin/main into your branch. Preserve both work histories. Do not force-push someone else's work.
- For each input ledger take the latest main array as the unchanged prefix, then append only your task's new records in dependency order. Retain exact source bytes. An unexpected duplicate ID or changed old record calls for investigation. Never renumber merged records.
- Reconcile any shared logic or documents with the other writer. Keep both sets of obligations. Regenerate derived views with the seal command. Never select one side of a generated-file conflict as final. Stage the resolved paths, rerun checks and request fresh review.
- The board detects published file overlap, not semantic conflict or unpublished work. GitHub Actions checks the submitted snapshot. Mandatory reviews and branch protection require separate repository settings.
