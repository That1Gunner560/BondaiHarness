# #144 | Validate a replacement catalog before retiring working plugins

Owner-side methods review, Task261231041736. [Lead](https://github.com/That1Gunner560/BondaiHarness/issues/144). No implementation, plugin execution, external trial or adoption.

**Decision:** If Bonsai owns a mutable extension registry, distinguish “plugin loaded” from “candidate catalog is usable.” At a reload boundary, construct a private candidate snapshot, use the real host-side catalog builder without invoking tools, then publish the complete snapshot in one step. Retain the last valid snapshot on failure. If Bonsai only reads an immutable startup catalog, prefer startup validation and defer hot replacement rather than adding a transaction manager.

| Method | Evidence and transfer | Minimal comparator and acceptance |
|---|---|---|
| Validate registered values in the consumer runtime, then materialize the composite catalog. | [OpenCode incident #35963](https://github.com/anomalyco/opencode/issues/35963) reports a plugin that loaded but whose tool came from a different module instance; the broken tool was never invoked. The next catalog build failed. This is host-side, not model-specific. | Compare import/schema-only validation with building the candidate using the same host resolver and permission profiles as serving. An incompatible candidate must be identified before publication; a healthy independent tool must still be advertised. |
| Stage all visible contributions, switch snapshots, retire old scopes after readers release them. | The incident reports closing healthy scopes before validation and immediate registry mutation. [Registry at the reported revision](https://github.com/anomalyco/opencode/blob/212c9f99ee2d082082a00f7074df950974747a2a/packages/core/src/tool/registry.ts#L140) explicitly handles stale calls; materialization snapshots registrations. The report's stale-call timeline is plausible, not proven. A staged swap is a proposed remedy, not a demonstrated Bonsai speedup. | Compare validate-only direct mutation with staged replacement and an old reader paused across the swap. Readers must see the whole old or whole new catalog, never a mix; failed updates preserve the old scope, successful updates release it after drain. An old call must not silently dispatch to a new implementation. |

**Distinct from [#88](https://github.com/That1Gunner560/BondaiHarness/blob/main/sources/research/investigationIssue88.md):** #88 screens behavioral regressions across provider/model changes. Here one invalid unused extension can break unrelated work *before* a model step, and a valid old snapshot can become unusable merely by disposing its backing scope too early. Repeating provider evaluations would miss this boundary.

**Limitations:** One external incident on a development build; no Bonsai plugin runtime, reload frequency, or production failure rate verified. G0 can validate only a catalog it owns; G1 cannot atomically replace provider-owned tools. A snapshot does not roll back arbitrary side effects from plugin activation. For a plugin that mutates external state during staging or cannot coexist with the previous version, keep restart-based replacement rather than claiming atomicity. On permission revocation, reject a pending call even if its old scope still exists; never auto-replay effectful calls.

researchStatus: experimentRequired
stopReason: External mechanism and scope distinguished; incremental benefit depends on a locally owned reload boundary.
budgetUsed: Four retrievals total: lead, external incident, neighboring report, pinned source code; one source follow-up. Target 4,000 estimated tokens; actual token usage unknown.
remainingWork: Confirm whether a mutable, locally owned catalog exists; if absent, park the reload trial.
experimentProposals: Unrun, offline, synthetic catalog comparator described above. Exercise an invalid addition, a failed replacement, and a valid replacement during a read. Observe what healthy readers actually see, wrong-generation dispatches, scope disposal and extra materialization time; no real plugin side effects or provider calls.
followUpLeads: None; attach the ownership check to the same proposal.
allocationRequests: None.
