# Request provenance proposal

The requester of a particular change is a separate observation from the GitHub submitting account, the declared agent and the scope authority. An optional matched receipt/change field can represent the requester without changing any authorization or attribution field. Existing immutable records and open task claims stay valid. Absence means unrecorded, never inferred.

Proposed proof: a task-scoped registered local reference whose digest pins a public request reference, carrying the requesting identity and exact issue/PR comment locator. Verify the actual comment author ID and content independently on GitHub. Offline CI verifies field shape, identity consistency, source binding and digest; it cannot authenticate the remote author or establish permission. Do not register a private chat transcript as evidence. A separate owner decision and reviewed adoption remain necessary for any mandatory future cutover.

Test deliberately cross-person requester and submitting account, separate history filters, old records without provenance, mismatched receipt/change, source mismatch, altered evidence, and requester attempting to confer submission/approval privileges. No change to author identity, permissions, live model, product, runtime or release.

researchStatus: completed (design proposal and synthetic verification, no external study).
stopReason: narrow design question sufficient for review; public confirmation and adoption remain separate.
budgetUsed: source review from current repository only; research token telemetry unknown, no external research or trial.
remainingWork: owner review and any verified public reference for the actual request; no fabricated evidence.
experimentProposals: none.
followUpLeads: none.
allocationRequests: none.
