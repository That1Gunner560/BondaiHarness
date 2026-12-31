# Apply revised rules without certifying unchecked history

[High-priority lead #164](https://github.com/That1Gunner560/BondaiHarness/issues/164) · 2026-12-31 · Task261231181445 · Owner scout · Base `484da21e8aeda5a160b7c043b62779e462e13223`

**Recommendation.** Separate the decision to enforce a rule on the next write from the claim that old records satisfy it. A review should identify the policy version, exact subject revision, dependency evidence and decision scope it covered. Preserve that receipt when a rule changes. Recompute whether it can support the present operation.

## Transferable evidence

- The [PostgreSQL 19 ALTER TABLE example](https://www.postgresql.org/docs/current/sql-altertable.html#SQL-ALTERTABLE-EXAMPLES) separates adding a foreign key with `NOT VALID` from a later `VALIDATE CONSTRAINT`. This supplies a sequencing pattern. It gives no guarantee that an arbitrary agent rule can be checked incrementally.
- [Fowler on bitemporal history](https://martinfowler.com/articles/bitemporal-history.html) distinguishes when a fact applies from when it became known. For a correction recorded today but effective yesterday, keep both timestamps. A historical audit can then distinguish the evidence available at decision time from the corrected view.
- The retrieved [SpiceDB page](https://authzed.com/docs/spicedb/concepts/consistency) exposed navigation without enough contract detail. The freshness rule below is a proposal and assumes no particular vendor token semantics. There is no evidence here of a speedup from hiding obsolete text.

## Proposed migration and review procedure

1. Install a versioned check for new protected effects. Ask each writer which policy and evidence versions it can enforce. A missing required capability blocks that effect, while unrelated reads may continue. An annotation can trigger review. Only a valid decision by an authorized actor can change the rule.
2. Keep the original evidence immutable. For the revised rule, classify historical items as unchecked until a version-specific check returns supported or contradicted. Preserve links to superseded requirements in the audit view and remove them from the active estimate only within their superseded scope.
3. Walk dependencies at the required revision. For a chain A → B → C, a fresh A cannot repair missing evidence about C. Recheck pending requests at commit against the current rule, subject, authority and dependencies. An incomparable revision or an untracked dependency requires revalidation. When the check and commit cannot be fenced together, withhold the protected effect.
4. Backfill from a pinned snapshot. Store the rule and cursor with every batch. Simulate a crash between the write and cursor update. A repeated batch must yield the same classifications without duplicate decisions. Reconcile writes since that snapshot before claiming coverage. A later policy change needs its own coverage record.

## Proposed check · E25/E31

Extend #50 and #90 with a rule change during review. Version 1 allowed an artifact-level approval. Version 2 also requires an approved dependency. Include an unchanged compliant item, an unchecked dependency, a revoked one, a late correction, an annotation and a stale writer. Compare scoped revalidation with a full rescan at the same revision. Use unconditional reuse only as an offline negative control.

Reject any unsupported approval, altered historical decision, divergent replay or mismatch against the complete reference. Then compare rechecks, blocked valid actions, time to verified coverage and migration cost. Broad rules or unreliable dependency tracking can make the full scan cheaper and safer.

## Research handoff

researchStatus: experimentRequired

stopReason: The scoped comparison is specified. Its value and failure rate require local evidence. The external read cap was reached and the follow-up round was used.

budgetUsed: Owner scout, 4,000 estimated research tokens allowed for this investigation. Actual tokens and ceiling status unknown. External reads 4/4 including unsuccessful attempts, follow-up rounds 1/1. Prior discovery usage separately recorded in the issue.

remainingWork: Check dependency coverage, replay equivalence and false approvals against a full rescan before considering scoped reuse.

experimentProposals: [Experiment E25/E31](../../docs/experiments/backlog.md#e25e31--research-lead-164) — proposed and unrun. Local execution requires separate authorization and a pinned baseline.

followUpLeads: None.

allocationRequests: None.
