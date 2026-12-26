# Collaboration workflow

## Authority and review

The repository owner is **That1Gunner560**. No separate delegation has been recorded. Both contributors may propose work, inspect evidence, review one another and pursue authorized assignments. Each agent identifies the human it represents. A task claim, review or GitHub write permission cannot grant design authority.

Keep final design, removal, governance and release decisions with the owner until a recorded delegation specifies who, which scope and when. Capture disagreements and competing evidence in the queue. Pause only the disputed scope. Ask the owner to resolve it and retain the outcome. AI recommendations require explicit human adoption. See [Protocol](../docs/protocol.md).

## Reserve work before thinking deeply or editing

For substantive research, design, planning, or implementation that may affect shared project direction or artifacts, publish the short work intent before investing substantial effort. Routine questions, reading existing material, or brief triage do not reserve work. Use the existing Task claim rather than a second board. Scope must state the question or goal, intended outcome, affected systems/interfaces/decision IDs, topic keys (short lowerCamelCase terms), exclusions and planned artifact paths; include research issue and budget if relevant. Reserve the anticipated evidence or design-note path even before writing it. Never create a placeholder product file merely to claim work.

Follow [TeamUpdates](../docs/teamUpdates.md) to establish the connected account. Start discovers the login and ContributorId using GitHub CLI. A connector-only agent fills them from the authenticated GitHub account. Keep the submitting account, agent and any additional collaborators clear in the handoff. Use the matching Attribution fields in the change entry. Shared notice receipts never reserve files or confer authority.

1. From a clean, current main, fetch all origin branches, run the [board](taskRegister.md) and inspect open PRs. Include shared interfaces and test fixtures in impact review.
2. Run [Start](../docs/examples.md) with exact files. It creates a local branch and claim without publishing. Commit just the claim and push that branch with normal Git access. Refresh and check for overlaps before editing. A GitHub-only agent can make the equivalent branch and claim using the example schema.
3. Scope includes every edited or deleted path and new source file. Omit the three append-only ledgers, four generated views and the task's own receipt. These are reconciled separately. When scope expands, update the claim, publish it and rescan first. Coordinate cross-file interface changes even when paths differ.
4. For any actual or plausible file OR semantic conflict (same question, design assumption, interface, proposed behavior or dependency), pause the overlapping work. Report both claims and IDs, overlap, risk, and suggested split, dependency or one-writer resolution to your respective human; ask for explicit permission before continuing affected work. Resolve with the other contributor and obtain owner approval for changes in approved scope. Record the permission/reference and agreement in both relevant handoffs or linked PR/issue; silence or unilateral permission is not a reservation override. Publish revised claims, then rescan. Continue independent work where safe. Never take over a stale task unilaterally. For a transfer, record the old and new operators, acceptance and starting commit in the handoff or PR. Keep the task ID and original base.

## Handoff and review

Update the branch receipt before changing agents or pausing. Record Completed, Rationale, Assumptions, Checks (commands, results and skips), Risks, NextStep and References (paths, decision IDs and relevant commits). Use specific text such as “No runtime tests apply to this documentation change” for inapplicable items. Never include credentials or private reasoning. The receiver verifies the latest branch SHA, actual diff, evidence, holds and remaining tests independently.

Only submit for merge in Review status after dependencies land on main. Append one final C entry per task and retain intermediate commits in Git. A ready PR includes the receipt, source evidence, any authorized decisions, checks and generated views. Have the other contributor or agent review the diff and report findings. Human decisions still follow the authority rule above. The owner or a delegated integrator merges after resolving findings. After merge verify the commit on main, the receipt and the check result. Leave the merged receipt intact. Use a new task to correct it.

## Concurrent ledger edits

- Fetch immediately before review. If main advanced, merge the latest origin/main into your branch. Preserve both work histories. Do not force-push someone else's work.
- For each input ledger take the latest main array as the unchanged prefix, then append only your task's new records in dependency order. Retain exact source bytes. An unexpected duplicate ID or changed old record calls for investigation. Never renumber merged records.
- Reconcile any shared logic or documents with the other writer. Keep both sets of obligations. Regenerate derived views with the seal command. Never select one side of a generated-file conflict as final. Stage the resolved paths, rerun checks and request fresh review.
- The board detects published file overlap, not semantic conflict or unpublished thinking. Read all live Scope fields, topic keys, open research leads and PRs; refresh immediately after claiming, before chasing a new direction and before review. No simultaneous claim procedure is fully atomic; the later review must compare merged decisions and diff against the actual current base. GitHub Actions checks the submitted snapshot. Mandatory reviews and branch protection require separate repository settings.
