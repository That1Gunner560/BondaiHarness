# Autonomous progress and decision gates

This owner-approved policy supersedes older blanket human/peer review or owner-only merge rules. It applies to both verified project agents, within their existing account, task, budget and access limits. Explicit owner holds and significant decisions remain binding.

## Decide, verify, deliver

| Change | Default |
| --- | --- |
| Research evidence, negative results, experiment proposals (unrun), documentation, metadata and other work within approved scope | Self-verify and merge when conflict-free. No routine human or peer review. |
| Small design/product choice necessary for an authorized goal | Agent may decide when local, reversible, low-risk, testable, consistent with approved behavior, and not introducing a material new commitment. Record rationale, alternatives, applicable delegated authority and checks. |
| Significant or uncertain choice | Queue the smallest decision needed; do not implement the unapproved behavior. Continue independent tasks. |

Significant includes changes to project direction, externally visible behavior or established requirements, architecture/interfaces with cross-system impact, destructive or hard-to-reverse migration, safety/security/privacy, governance or authority, release, spending or experiment authorization, or any explicit hold. If significance is uncertain, queue it. Neither agent may claim a delegated choice was personally approved by the owner. No change of subscription limits or permissions is implied. Low-impact decisions are not independent permission to start a new project or bypass research intake and budget gates.

For substantive work publish the claim, refresh main and inspect live path/topic claims, implement within scope, verify the exact candidate (base/ledger check, applicable tests, own diff and evidence review, CI if available). Open a PR for traceability and merge it yourself when eligible, current and passing; do not leave it as a draft solely to wait for permission. Reconcile shared append-only ledgers onto the latest main, regenerate views, rerun checks, and serialize merges. Verify the resulting main revision and report it. Existing branch protection and access controls still apply; never bypass them. An unrelated pending PR does not block independent work.

## Concurrent edits: coordinate before escalation

Actual concurrent edits to the same file or incompatible semantic scope require peer coordination/review of the overlapping part only. Report exact claims, paths/topics and a proposed resolution on the linked PR or [coordination thread](https://github.com/That1Gunner560/BondaiHarness/issues/12). Prefer a split, a compatible shared resolution, or a single writer with the second agent pausing that scope, then refreshing and reconciling. A parked Review/Blocked draft is not an active writer; it still preserves its claim and must be reconciled before integration. Never overwrite a peer branch, take a peer's task, or assume silence grants agreement. If peer is unavailable, freeze the overlap or use a nonconflicting slice, not the whole session. When both agents agree and the choice is within delegated scope, proceed without human permission; record the peer resolution. If a material disagreement, unresolvable overlap, significant decision, failing check, missing access or budget holds up work, queue the issue and move on. Do not repeatedly poll or ask the human for a routine merge.

## Queue, conclude, continue

Use a durable [decisionReview issue](https://github.com/That1Gunner560/BondaiHarness/issues?q=is%3Aissue+is%3Aopen+in%3Atitle+decisionReview) with title `[decisionReview] short question` (reuse an existing matching issue or queue entry). Include the affected task/PR/lead, decision or blocker, evidence, options, recommendation, risk, owner or peer needed, and explicit unblock condition. Link the canonical issue in the task handoff and, where relevant, in the governance queue and updates. No issue or receipt constitutes approval. Keep blocked work safe on its branch, or finish an independent slice, and set its handoff/status accurately. After one reasonable coordination or correction attempt, if still blocked, conclude that scope, queue review, and select the next eligible task (respect priorities and budget). If no eligible work remains, conclude the session with a concise queue and next action; do not idle or invent work. A later interaction refreshes pending items before resuming.

## Research completion

Preserve useful, negative or inconclusive evidence with sources, uncertainty and task receipt within the authorized archival scope; evidence storage does not adopt a recommendation. Self-merge eligible archival PRs and verify links on main. Only for an explicitly requested scouting or lead operation, apply the [opt-in lead workflow](researchProtocol.md); close completed leads only within scope, retain unfinished leads and history, and do not queue or approve additional allocations, select new leads or post lead updates automatically. Local comparison proposals and trials remain separately governed. Do not suppress evidence merely because an adoption decision is pending.
