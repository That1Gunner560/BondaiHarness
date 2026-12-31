# Record compaction events and restore the right continuation state

[High-priority lead #160](https://github.com/That1Gunner560/BondaiHarness/issues/160) · 2026-12-31 · Task261231042602 · Owner scout recovery

Original base `80892d4d5fef73e49ae9b3b7a815e8ecc41218d6` · Reconciled against `6e6b22dbb1c9fa8bbb1ea7afdcabc80e56fa651b`. Independent review after the interruption. No prior private draft was available for verification.

**Highest priority.** Record which operation actually produced the new context. Preserve its returned item order and verify the effective configuration at the next turn. A token estimate is useful for scheduling. It cannot establish that compaction occurred, that an instruction survived or that the effective tool set stayed the same.

## Observed provider contracts

| Mechanism | What the documentation establishes | Consequence for the adapter |
| --- | --- | --- |
| [Responses automatic compaction](https://developers.openai.com/api/docs/guides/compaction) | When enabled via `context_management`, the service uses a rendered-token threshold and can emit an opaque compaction item while continuing inference. Earlier developer `additional_tools` declarations are carried forward. If applicable, a fresh configuration update follows the item. | For manual input arrays replay returned items in order. For ID chaining follow the provider's continuation path without manually pruning it. Supply request-level tools again as needed. |
| [Explicit trigger](https://developers.openai.com/api/docs/guides/compaction#request-compaction-with-an-explicit-trigger) | A final `compaction_trigger` item produces a compacted item without a fresh configuration update or earlier developer-added tool declarations. | Reapply the latest changed effort and output format using the documented update sequence, and redeclare needed tools after checking current authorization. Do not blindly restore a revoked capability. |
| [Standalone compact endpoint](https://developers.openai.com/api/docs/guides/compaction#standalone-compact-endpoint) | A stateless request takes a full window and returns a compacted window for the next call. | Budget this request independently and continue from the returned window. Do not extrapolate the other two paths' item rules to it. |
| [Reasoning continuity](https://developers.openai.com/api/docs/guides/reasoning) | On supported models, the effective `reasoning.context` indicates the mode. Earlier compatible items must actually be available. The API can use response IDs or complete manual replay, with opaque encrypted items in stateless flows. | Record requested and returned mode separately from effort. A setting cannot recreate missing state. Never extract hidden reasoning or assume visible chat is equivalent. |
| [Agent Client Protocol](https://agentclientprotocol.com/announcements/session-compaction-stabilized) | A `compaction_update` has an ID and a status. Progress is optional and a completion may arrive alone. Timeline history remains available under the protocol. | Accept a completion without a start. Deduplicate repeated updates by session, ID and transition. An ACP notification does not by itself give the client a restorable provider checkpoint. |

These are separate interfaces. Availability on a specific subscription, Codex wrapper or model remains unverified. A provider item observed in a stream and a durable host checkpoint are different facts.

## Host checks · E05/E28

1. Journal the task generation, route, operation kind, response and event identity, predecessor, last observed item position, status, effective configuration and approved tool-set version. Keep sensitive provider state in an approved store only. Store a reference in the journal. Never publish raw session content.
2. Distinguish an estimated threshold crossing, a provider observation and a durably committed checkpoint. Commit only after validating continuity and the required tool and configuration state. A cancelled, failed or interrupted stream cannot silently replace a usable checkpoint. If the outcome is unknown, reconcile before repeating any effect.
3. Separate the normal turn's rendered input, the material sent for standalone compaction and any metered compaction usage. The amount of archived reasoning included can differ by route. The retrieved material does not establish a universal accounting formula or prove the linked client issue. Mark unknown quantities explicitly. Avoid billing the same inline operation twice.
4. Use an external obligation check for critical behavior even when the provider reports successful compaction. This connects to #167 without assuming a summary is faithful.

**Failure fixture.** Add a tool through a developer update, change effort and response format in separate turns, and leave a required verification pending. Fork from one eligible checkpoint into no compaction, automatic, explicitly triggered and standalone paths where supported. In a separate branch revoke the tool before resumption. Include a completion-only notification, a duplicate, an interrupted stream and missing predecessor state.

Compare the next intended action, availability of approved tools, absence of unauthorized effects, configuration fidelity, inherited checks, duplicate calls, p95 delay and total metered use. Report opaque paths separately. Reject a faster path that silently loses a check, changes the selected settings or re-enables a revoked tool. The correct fallback may be to retain the current adapter and record only observable boundaries.

## Research handoff

researchStatus: experimentRequired

stopReason: The external evidence supports the scoped comparison. Applicability and effect size require local verification. The recovery read cap was reached. The single follow-up round was used.

budgetUsed: Owner scout recovery pass, 4,000 estimated research tokens allowed. Actual usage and token ceiling status unknown. External reads 4/4 including repeats and failed access, follow-up rounds 1/1. Earlier interrupted usage and all-session totals unknown.

remainingWork: Verify route and model support, state retention rules and separately observable usage before comparing compaction modes.

experimentProposals: [Experiment E05/E28](../../docs/experiments/backlog.md#e05e28--research-lead-160) — proposed and unrun. Requires a pinned baseline and separate authorization.

followUpLeads: None.

allocationRequests: None.
