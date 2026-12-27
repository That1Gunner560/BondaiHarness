# Failed patch recovery — dependency-closed bounded salvage

**Status:** Independent owner review pending; methods-only archival of
previous separately authorized bounded preparation. No official local trial,
new retrieval, allocation, product adoption, backlog or prior-note change.

**Pinned context:** [main 3d85dbc0](https://github.com/That1Gunner560/BondaiHarness/tree/3d85dbc0aa30594290750a8e1102e6551848ec05),
[issue #25](https://github.com/That1Gunner560/BondaiHarness/issues/25), [claim 15bb9c99](https://github.com/That1Gunner560/BondaiHarness/tree/15bb9c997fc1a0bfc2232da8950a61c8e796c3ad)
and [issue receipt](https://github.com/That1Gunner560/BondaiHarness/issues/25#issuecomment-8111878673).
Relevant decisions: D243359284510N02–N03, D297162547456N01 and
D860017756807N02; Q001 remains open. Existing
[experiment backlog](https://github.com/That1Gunner560/BondaiHarness/blob/3d85dbc0aa30594290750a8e1102e6551848ec05/docs/experiments/backlog.md)
and [trial template](https://github.com/That1Gunner560/BondaiHarness/blob/3d85dbc0aa30594290750a8e1102e6551848ec05/docs/experiments/trialTemplate.md)
are unchanged. This archive preserves the distinct topic and its prior
method evidence in a consolidated review package, not new investigation.

## Select a safe isolated recovery, not destructive rollback

Prefer bounded salvage in a disposable proposal workspace only with a
known-good exact base, reproducible specific regression, independent useful
in-scope changes and clear ownership. Otherwise park the failed proposal
and continue from the last accepted state. This is a subset-recovery
question, not the separate restart-decision study #16.

Freeze tested base and failing candidate identities, test/environment
versions, inventory, target failure signature and unchanged evaluator.
Verify base passes and candidate reproduces the *same* specific failure.
Partition agent-owned modifications from human/peer edits; preserve
protected edits in their current workspace. If incorporating later human
work, reconcile explicitly and invalidate stale evidence and approval.
An isolated worktree is useful staging, not a security boundary.
Uncertain ownership or external effect requires hold/reconciliation, not
blind inverse, replay, reset or deletion.

Group semantic dependencies: implementation with required schema/API,
call sites, registrations, generated inputs/outputs and invariant tests.
Probe only dependency-closed subsets and complements within a preset
budget. Report target reproduced, target absent, or inconclusive/other
failure; a build/configuration/infrastructure error, unknown effect,
missing inventory or skipped check is not a safe pass. Cache only exact
candidate/environment/oracle identity. Preserve attempts and observations;
do not assume monotonicity or equate a minimal failing set with maximum
useful retained work.

Use probes only to prioritize salvage. Test the **exact combined**
candidate afresh using full required independent checks, protected edits
and invariants. If several combinations pass, prefer preserved already-
approved acceptance obligations, not number of lines. Report dropped
requirements. Acceptance still requires current authorized evidence, not
an old pass from a subset. If no trustworthy base/failure, overlapping
ownership, infeasible dependency, no fresh evaluator, no meaningful
progress or cap reached, park for a fresh scoped proposal. An actual
applied effect requires a separately authorized host-owned inverse with
exact current preimage/effect identity; unknown effects remain held.

Illustrative untested interaction: baseline producer emits once and
consumer deduplicates. A adds producer retry (baseline consumer protects);
B removes deduplication (baseline producer unique). A and B each pass
alone, but their union double-applies events, violating one-effect
invariant. Separate passes cannot qualify the union. Preserve the
deduplication protection or explicitly approved equivalent; if
requirements are inseparable, hold the pair for authorized correction.

## Previously inspected primary methods

- [Zeller, ESEC/FSE 1999](https://www.st.cs.uni-saarland.de/publications/files/zeller-esec-1999.pdf):
  isolate regression-inducing interactions with invalid configurations
  and granularity in mind; passing subsets may fail in combination.
- [Zeller and Hildebrandt, IEEE TSE 2002](https://www.cs.purdue.edu/homes/xyzhang/fall07/Papers/delta-debugging.pdf):
  target failure, success and inconclusive results across subsets and
  complements; deletion-minimal is not globally optimal and probe counts
  can grow quadratically.
- [Git worktree documentation](https://git-scm.com/docs/git-worktree):
  separate linked work areas help stage candidates, not security sandboxing.
- [Git apply documentation](https://git-scm.com/docs/git-apply):
  applicability checks are mechanical, not proof of semantic correctness
  or authority.

These are prior method sources; none proves the full recovery policy or
empirical savings in agent-driven development.

## Prospective comparison (unrun)

Pair same known base, intended approved obligations, protected human-edit
fixtures, test inventory, model/tools and finite resource cap. Compare
bounded dependency-closed salvage against parking only the unaccepted
agent-owned proposal and producing a fresh proposal. Include interacting
pair, mandatory dependency and unrelated human-edit cases. Preserve exact
all-attempt records, target and combined results, inconclusive failures
and resource exhaustion. Measure verified useful obligations retained,
combined protected regressions, preserved human edits, final independent
acceptance, time to first verified useful revision, probes, resumption,
human rescue, total cost and uncertainty. Do not infer tokens or price from
missing telemetry. Reject protected regression or ownership loss; do not
recommend salvage if total recovery cost or verified retained work fails
the predeclared decision threshold. No empirical win is established.

```text
researchStatus: experimentRequired
stopReason: Dependency-closed salvage rule and interaction counterexample identified; comparative recovery benefit remains unmeasured.
budgetUsed: Earlier separately authorized bounded preparation: four selected primary sources (two papers and two official Git documents), one bounded follow-up; exact token/source-fetch/usage telemetry and cumulative limit status unknown; no new retrieval, official trial or allocation.
remainingWork: Owner review, Q001 and separately authorized resource-capped paired salvage versus fresh scoped proposal comparison with independent acceptance.
experimentProposals: One candidate bounded salvage comparison only, proposed/unrun; no backlog mutation.
followUpLeads: none.
allocationRequests: none; local comparative evidence is needed.
```
