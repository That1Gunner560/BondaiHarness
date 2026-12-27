# Milestone ordering methods — prove the high-risk seam early

**Status:** Scoped methods recommendation, independent review pending. No
architecture decision, product checkpoint change, official local trial,
allocation or adoption. This note archives previously inspected source
observations and separately authorized synthetic feasibility evidence.

**Pinned context:** [main 3d85dbc0](https://github.com/That1Gunner560/BondaiHarness/tree/3d85dbc0aa30594290750a8e1102e6551848ec05),
[issue #19](https://github.com/That1Gunner560/BondaiHarness/issues/19),
[claim at a3cca2c5](https://github.com/That1Gunner560/BondaiHarness/tree/a3cca2c54be4caf5b5404dda4e1f8bbf409cbdbb)
and [issue receipt](https://github.com/That1Gunner560/BondaiHarness/issues/19#issuecomment-8111624638).
The [experiment backlog](https://github.com/That1Gunner560/BondaiHarness/blob/3d85dbc0aa30594290750a8e1102e6551848ec05/docs/experiments/backlog.md)
and [trial template](https://github.com/That1Gunner560/BondaiHarness/blob/3d85dbc0aa30594290750a8e1102e6551848ec05/docs/experiments/trialTemplate.md)
remain unchanged. Relevant decisions: D243359284510N02–N03,
D297162547456N01 and D860017756807N02. Q001 remains open.

## A testable split/keep criterion

Split a task at a boundary only when both sides have a stable, explicit
interface, independently falsifiable acceptance checks, scoped writable
inputs, and a concrete integration check that can run when both sides
are available. An unknown external dependency, safety boundary, or other
high-risk seam warrants an early proof on the smallest useful permitted
end-to-end path, not an untested assumption hidden in a downstream task.
Test prerequisites first so that absence of the environment is distinguishable
from actual interface failure. Simulation is useful to test a local
contract but must not be labelled a real external capability test.

Keep tightly coupled invariant transitions together when separating them
would allow inconsistent intermediate state, introduce unclear ownership,
or require repeated cross-worker negotiation or rework before a stable
contract exists. For example, a durable state change and the receipt
that determines whether replay is permissible belong to one coordinated
transition until their consistency contract is established. That does not
require a monolithic implementation, one worker forever, or bypass of
independent review. Split subsequent independently verifiable changes
after the seam is proven. Account for cross-boundary integration and
review as explicit work, rather than treating them as free.

## Ordering recommendation and counterexample

Prefer this planning sequence, subject to prerequisites and independent
authority: (1) minimal prerequisite and environment setup, (2) a small
real walking proof of the riskiest essential seam, with a failure/recovery
case and current independent checks, (3) broaden coverage to essential
interacting paths before deepening nonessential features, (4) polish and
later optimizations. Keep the goal, retained obligations, and proof
requirements fixed across milestone orders. Advance upon falsifiable
evidence, not the count of isolated feature checkboxes.

Dependency-first remains necessary when no useful artifact can run before
a prerequisite. Risk-first isolated checks can outperform a vertical slice
when establishing the shared environment is expensive or irreversible,
when the seam's behavior can be falsified more cheaply in isolation, or
when interfaces are already established and integration will add little
information. For a hypothetical example, suppose a one-hour reversible
interface probe would reject a failing serializer without a full three-hour
environment setup. If that seam is the only uncertainty and the isolated
probe is faithful, doing the expensive integration setup first incurs
avoidable cost on an early negative result. Conversely, if individually
green modules can disagree on the actual wire format only during real
integration, isolated success is inadequate. These are illustrative
tradeoffs, not measured Bonsai hours or probabilities.

Record the cost of prerequisites and experiments, the exact uncertainty
each proof can and cannot resolve, and the expected rework/handoff cost.
Attempt a cheaper reversible probe before an irreversible or expensive
integration when it can resolve the **same** question; otherwise make a
small permitted real seam proof an explicit early checkpoint.

## Previously inspected primary sources

- [OpenAI, Harness engineering](https://openai.com/index/harness-engineering/):
  checked-in plans, iterative feedback and end-to-end vertical loops motivate
  making work and verification immediately legible. This is engineering
  experience, not a controlled milestone-order comparison.
- [OpenAI, Running long-horizon tasks with Codex](https://developers.openai.com/blog/run-long-horizon-tasks-with-codex):
  motivates a durable task plan, verification and continued work over
  long-running development; does not establish the optimal order for this
  project's integrations.
- [Doc2Harness](https://arxiv.org/abs/2610.20344), previously reviewed
  abstract-level finding: failures span multiple modules or cross-cutting
  requirements. This motivates integration checks, not a causal result
  comparing planning sequences.
- [SWE-Maintain](https://arxiv.org/abs/2610.14768), previously reviewed
  abstract-level finding: later maintenance should be evaluated conditional
  on working prior behavior and preserve earlier functionality. Require
  retained protection and comparable final tasks in any ordering comparison.

These are prior locators; no literature was newly retrieved here.

## Offline synthetic walking-proof evidence, not ordering efficacy

A separately authorized integrated synthetic Rust walking fixture was
independently exercised: 11/11 independent checks and two additional adverse
checks. Actual frozen input and independent tests observed epoch 0 compile
exit 0 / test exit 101, epoch 1 passing, and epoch 2 rollback restoring the
failing initial behavior; stale evidence and unknown effects were held.
That illustrates a small build/edit/verify/restore slice revealing a
meaningful behavior transition, not green-only evidence. It is not proof of
a native Windows workflow, provider integration, real project safety,
comparative scheduling, or large project efficiency. No hidden test material,
private artifact data or paths are included.

## Candidate matched comparison, proposed only

If separately authorized and Q001 baseline resolved, pre-register a
common bounded initial subsystem, exact requirements, independent acceptance
and retained-behavior checks, and a dependency map with explicit unknown
seams. Use identical scope, initial state, team resources, model/tool
access, budget and independent verification across three candidate orders:
dependency-first, highest validated uncertainty first, and earliest
minimal vertical integration. Fix necessary prerequisites before meaningful
order choices; randomize paired allocation/order across comparable tasks.
Freeze the final expected protected behavior and keep the later task
genuinely unsolved. Record assigned and achieved order, deviations and
their cause. Do not compare a smaller risk-probe task to an entire build.

Charge environment setup, failed probes, modifications, planning,
coordination, verification, repair, integration, rework and repeated
retention checks, plus discarded work and human rescue. Report time/cost
to first meaningful independent seam evidence, time to discover blocking
constraints, final verified requirement completion, protected regressions,
and total time/cost of equal final scope. Do not infer usage from missing
telemetry; record unknown and any excluded costs explicitly. Compare paired
differences and uncertainty under a predefined finite budget and stop rule.

Stop on unapproved irreversible effects, a protected-behavior regression,
unavailable independent baseline/evaluator, or cap. A strategy that
discovers faults earlier but increases total verified-work cost is not
automatically superior. Refute the proposed advantage for a comparison if
early walking proof neither reduces time to meaningful seam evidence nor
improves end-to-end retained-work cost, or if protected behavior regresses.
An inconclusive comparison establishes no gain. No automatic adoption even
if a local result is favorable.

```text
researchStatus: experimentRequired
stopReason: narrow split/keep and ordering rule with counterexample archived; comparative ordering benefit requires local evidence.
budgetUsed: previously reviewed primary locators and separate synthetic feasibility check; exact prior source/round/token counters and token-limit status unknown; no new retrieval, allocation or official trial in this note.
remainingWork: independent owner review, Q001 baseline and separately authorized matched finite comparison, with costs and retained behavior.
experimentProposals: candidate matched ordering comparison only; proposed/unrun, no official ID or backlog mutation.
followUpLeads: none.
allocationRequests: none; local comparative evidence is needed.
```
