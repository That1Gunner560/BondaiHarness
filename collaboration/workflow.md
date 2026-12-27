# Collaboration workflow

## Authority and review

The repository owner is **That1Gunner560**. Both verified agents have the bounded autonomous delivery and minor-decision delegation in [autonomous progress](../docs/autonomousProgress.md). They may self-merge verified, nonconflicting in-scope work. The separate deep allocation toggle remains narrow; neither authority permits unauthorized trials, spending, significant decisions or releases. Identify the represented human and preserve evidence.

Queue significant or uncertain design/product choices, removals, governance, authority and release decisions for explicit owner approval. Make only local, reversible, low-risk choices within authorized goals under the standing delegation; log rationale and checks. A proposal or merge does not imply adoption. Capture disagreements; pause only disputed scope and continue eligible work.

## Reserve work before thinking deeply or editing

For substantive research, design, planning, or implementation that may affect shared project direction or artifacts, publish the short work intent before investing substantial effort. Routine questions, reading existing material, or brief triage do not reserve work. Use the existing Task claim rather than a second board. Scope must state the question or goal, intended outcome, affected systems/interfaces/decision IDs, topic keys (short lowerCamelCase terms), exclusions and planned artifact paths; include research issue and budget if relevant. Reserve the anticipated evidence or design-note path even before writing it. Never create a placeholder product file merely to claim work.

Follow [TeamUpdates](../docs/teamUpdates.md) to establish the connected account. Start discovers the login and ContributorId using GitHub CLI. A connector-only agent fills them from the authenticated GitHub account. Keep the submitting account, agent and any additional collaborators clear in the handoff. Use the matching Attribution fields in the change entry. Shared notice receipts never reserve files or confer authority.

1. From a clean, current main, fetch all origin branches, run the [board](taskRegister.md) and inspect open PRs. Include shared interfaces and test fixtures in impact review.
2. Run [Start](../docs/examples.md) with exact files. It creates a local branch and claim without publishing. Commit just the claim and push that branch with normal Git access. Refresh and check for overlaps before editing. A GitHub-only agent can make the equivalent branch and claim using the example schema.
3. Scope includes every edited or deleted path and new source file. Omit the three append-only ledgers, four generated views and the task's own receipt. These are reconciled separately. When scope expands, update the claim, publish it and rescan first. Coordinate cross-file interface changes even when paths differ.
4. For actual or plausible path/topic overlap, contact the peer first, record the claims and proposed split or single-writer sequence in the linked PR/coordination issue. Peer-review actual concurrent overlapping edits; reconcile by agreement without human permission when within scope. A parked Review/Blocked draft must be preserved and reconciled, not treated as an active edit. If unresolved or significant, queue review, pause only that slice and move on. Never take over another task or overwrite its branch. For a transfer record acceptance and starting revision; preserve task ID and original base.

## Handoff and review

Update the branch receipt before changing agents or pausing. Record Completed, Rationale, Assumptions, Checks (commands, results and skips), Risks, NextStep and References (paths, decision IDs and relevant commits). Use specific text such as “No runtime tests apply to this documentation change” for inapplicable items. Never include credentials or private reasoning. The receiver verifies the latest branch SHA, actual diff, evidence, holds and remaining tests independently.

Submit merge-ready work in Review status after dependencies land; this status records readiness, not mandatory peer approval. Append one final C entry per task and retain intermediate commits. Self-verify scope, evidence and tests, refresh the base, reconcile ledgers, open a PR and self-merge eligible nonconflicting work after passing checks. Peer review is required only for actual concurrent overlapping edits; resolve directly or queue an irreconcilable issue. Significant choices need owner disposition before adoption, not before archival. Verify main and leave the merged receipt intact.

## Concurrent ledger edits

- Fetch immediately before merge. If main advanced, merge the latest origin/main into your branch. Preserve both work histories. Do not force-push someone else's work.
- For each input ledger take the latest main array as the unchanged prefix, then append only your task's new records in dependency order. Retain exact source bytes. An unexpected duplicate ID or changed old record calls for investigation. Never renumber merged records.
- Reconcile any shared logic or documents with the other writer. Keep both sets of obligations. Regenerate derived views with the seal command. Never select one side of a generated-file conflict as final. Stage the resolved paths, rerun checks; request peer review only where actual concurrent edits overlap.
- The board detects published file overlap, not semantic conflict or unpublished thinking. Read all live Scope fields, topic keys, open research leads and PRs; refresh immediately after claiming, before chasing a new direction and before review. No simultaneous claim procedure is fully atomic; the final verification must compare merged decisions and diff against the actual current base. GitHub Actions checks the submitted snapshot. Mandatory reviews and branch protection require separate repository settings.

Requester attribution is separate from claim ownership. If a task records optional `requestProvenance`, add it only after identifying the exact public source and verifying the requesting account; mirror it in the final change record, pin the scope-owned local reference and matching `requestEvidence` metadata, and preserve the normal contributor/agent and decision authority fields. Leave ambiguous and pre-existing history unrecorded; do not infer or backfill. A private request may be confirmed publicly using a minimal project-only summary with permission, without publishing the private conversation. See [request provenance](../docs/teamUpdates.md#requested-by-prospective-recording).
