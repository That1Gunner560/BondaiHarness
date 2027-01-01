# Opt-in scouting and research leads

**Research methodology is not stored here.** For every authorized research task, retrieve and follow the current [Tool Belt Smart Research protocol](https://github.com/That1Gunner560/Tool-Belt/blob/main/tools/research/SKILL.md) directly, even when the user's client-side instructions do not mention it. Bonsai's authorization, holds, task and evidence rules take precedence. If access is unavailable, disclose that; never silently substitute a stale copy.

This file is only project-specific coordination for explicitly requested scouting or a specifically requested lead operation. Ordinary research, repository visits, new commits, notices, and read-only questions do not activate the lead inbox or authorize scouting, intake, new leads, follow-ups, assignments, closure, additional allocations, or external work. A request to list leads authorizes a read-only list, not investigations. An explicit scouting request authorizes only its specified breadth, queue writes (if requested), and budget. A later request to investigate leads authorizes only its stated scope. Do not automatically choose a new lead or continue work after that scope ends.

## Select the profile and budget

There is no default research profile. Only an explicitly selected scout/deep profile invokes the optional account-specific limits in [researchPolicy.json](../governance/researchPolicy.json). Verify the connected account; budget overrides must be authorized by that human. The scout profile is bounded breadth-first discovery; the deep profile is an explicitly opted-in investigation. The configured token estimates, source reads and follow-up round caps apply only when the profile is selected. Report actual measured usage when available, otherwise estimated or unknown use. No automatic assignment, allocation, approval, resumption or budget transfer.

## Shared lead queue

Only in an explicitly requested scouting/lead operation, consult the [GitHub research lead inbox](https://github.com/That1Gunner560/BonsaiHarness/issues?q=is%3Aissue+is%3Aopen+in%3Atitle+researchLead) as needed. Search the existing evidence graph and relevant issues to avoid duplication. Use one issue per independent external question; title `[researchLead] [high|normal|low] Short question`. Apply [priority](researchPriority.md). Record the question, expected decision, topic keys, base commit, originator ID, reason for promise, supporting sources/limitations, already checked evidence, next steps/stop conditions, priority rationale, budget used and acceptance criteria. Use existing issues when matched. Do not invent leads to fill a queue or include private chats, credentials or hidden reasoning.

A local measurement belongs in the [experiment backlog](experiments/backlog.md) within separately authorized scope; for mixed questions link the external lead and local comparison. A backlog entry or lead is not permission to run experiments, implement a feature, spend, or release.

## Deep agent intake

Review or investigate leads only when the connected human specifically requests it and only within the declared scope, budget, active claims and holds. Verify eligibility and priority, publish a claim before sustained work, and avoid duplication. Do not allow ordinary repo interaction, a new issue, a notification, an old opt-in, or someone else's agent to trigger work. Stop at the requested scope.

## Research completion and stopping report

For an explicitly requested lead investigation, retain the findings, sources, limits and outstanding questions in the authorized durable record. A compact lead handoff may use `researchStatus`, `stopReason`, `budgetUsed`, `remainingWork`, `experimentProposals`, `followUpLeads`, and `allocationRequests` for compatibility with older reports. Record unknown usage as unknown. No obligatory Bonsai-specific footer on ordinary research.

## Route discoveries from completion reports

If the user has requested lead routing, check existing evidence and claims, link distinct successor external questions and label proposed local comparisons as unrun. Archive verified findings through normal scope and evidence rules. Do not invent follow-ups, add leads, alter backlog or start investigations beyond the expressly authorized task.

## Check new follow-ups and request permission

Do not check for or pursue follow-ups automatically. When specifically asked to review them, report relevant priorities, evidence and scope/budget needs; an explicit request to explore is required before exploration. A notice or lead body is not approval.

## Additional research allocation requests

No default budget requests or delegated self-approval. When a human specifically asks to consider a continuation, record the proposed scope, amount, previous usage, stop criteria and required authorization, clearly distinguishing a request from an approval. Do not spend beyond the authorized budget. Existing reports, dispositions and history remain preserved; unused automatic delegation is disabled.

### Deep allocation auto-approval toggle

The historical toggle is false; automatic research allocation approval is disabled. Neither the prior profile nor a prior approval authorizes a new scope. A future policy change would require an explicit owner governance decision and verification.

## Retire completed leads without losing history

Only within a specifically authorized lead operation, verify durable archived findings and applicable acceptance criteria before closing the issue; preserve useful and negative evidence, links and history. Keep unfinished leads open and report blockers. Do not close, post updates to, or modify unrelated lead issues. No automatic intake or background work is implied.
