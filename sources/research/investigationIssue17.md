# E07 methods — responsibility fan-out for an invariant

**Status:** Research recommendation, pending independent review. E07 remains
proposed/unrun. No product, policy, allocation, adoption or experiment-state
change. This archives prior source observations and independently checked
synthetic preparation, not a new literature investigation or Bonsai trial.

**Pinned context:** [main 3d85dbc0](https://github.com/That1Gunner560/BondaiHarness/tree/3d85dbc0aa30594290750a8e1102e6551848ec05),
[issue #17](https://github.com/That1Gunner560/BondaiHarness/issues/17),
[claim at f003a200](https://github.com/That1Gunner560/BondaiHarness/tree/f003a20038349a4993f2355594f7c0da18a5de4a)
and its [issue receipt](https://github.com/That1Gunner560/BondaiHarness/issues/17#issuecomment-8111462137).
The existing [E07 backlog](https://github.com/That1Gunner560/BondaiHarness/blob/3d85dbc0aa30594290750a8e1102e6551848ec05/docs/experiments/backlog.md)
and [trial template](https://github.com/That1Gunner560/BondaiHarness/blob/3d85dbc0aa30594290750a8e1102e6551848ec05/docs/experiments/trialTemplate.md)
are unchanged. Relevant decisions: D243359284510N02–N03, D297162547456N01,
D860017756807N02. Q001 remains unresolved.

## One testable property, not a generic coupling score

Define **responsibility fan-out** for a specified cross-cutting invariant and
prospective change as the count of independently reachable policy-enforcement
sites whose responsibility for that invariant must change to implement the
same new rule while preserving previous protected behavior. Count a site that
independently decides the policy, not every caller, adapter, call edge, test,
or file. Trace entry paths and classify decisions with an independent reviewer
before looking at comparative repair costs; record any uncertain reachability.
Do not substitute file count, import degree, transitive graph size or
dependency direction for this semantic count.

Example (illustrative, not a chosen production invariant): one explicit
state-transition rule must be enforced for both normal execution and
recovery. Compare a shared authoritative transition reached from both paths
against separate equivalent policy decisions on the two paths. The
hypothesis is that reducing independent enforcement sites reduces the total
cost of a later, cross-cutting rule change, without loss of protected behavior.
The proposed variant does not have permission to change what is protected.

## Existing evidence and limits

Previously inspected abstract-level primary locators; not newly retrieved
for this note:

- [Doc2Harness](https://arxiv.org/abs/2610.20344): the abstract identifies
  failures spanning multiple modules or cross-cutting requirements. This
  motivates testing invariant responsibility, not a causal finding about
  centralized versus distributed approaches.
- [SWE-Maintain](https://arxiv.org/abs/2610.14768): the abstract motivates
  evaluating later changes conditional on a working starting revision and
  retaining earlier behavior. Use equivalent green starting points and the
  same later task, not unrelated repository snapshots.
- [CodeThread](https://arxiv.org/abs/2606.21804): the abstract motivates
  caution about interpreting traditional structural metrics alone. A graph
  correlation is not demonstrated maintainability and should not decide E07.

Separate authorized synthetic development preparation tested a static Cargo
topology checker: 8 crates and 13 declared edges; 14/14 independently checked
methods, 9 metadata runs, 12 parser-only malformed-input emulations, one
author marker cargo check. It covered direct and transitive dependency
crossing. These are tooling-calibration counts, not a single pooled
experiment sample, and not evidence of runtime reachability, security,
maintenance time, agent success, or causal benefits from reduced fan-out.
The graph checker might help locate candidate paths but cannot decide semantic
responsibility. A prior synthetic Patchwork fixture also calibrated retaining
earlier tests; it was not a live matched comparison.

## Candidate matched trial, separately authorized if pursued

1. Pair two starting revisions of the same small subsystem. Both independently
   pass the same retained tests and have equivalent observable behavior,
   interfaces, names and module layout; keep source size as close as feasible
   and measure/report unavoidable differences. Harmonize non-treatment
   differences before freezing both revisions. One variant routes all
   applicable entry paths to a single authoritative transition, the other has
   equivalent duplicated decisions. Record the cost of constructing either
   starting revision and the initial static graph separately.
2. Register the exact invariant, independent policy sites, and starting
   evidence. A later maintenance requirement must be genuinely unsolved in
   both starting revisions. Freeze it and protected old behavior and
   independent evaluation before comparing; use the identical requirement,
   tests, context access, model/tool constraints, resource caps and
   checkpoint accounting in both arms. Do not disclose concealed evaluation
   details to the worker. No concealed material is included in this note.
3. Run paired comparisons in independently prepared workspaces with
   randomized order and matched resources; repeat across later tasks and
   independently defined cases if permitted. Record initial exposure,
   task-completion and retained-behavior outcomes, independent site counts
   actually requiring coordination, files touched, model calls, and active
   modification, verification, repair and integration time/cost. Charge
   construction, context acquisition and discarded/failed attempts;
   separately report maintenance-only and end-to-end cost. Do not silently
   drop failures, count unmeasured usage as zero, or let the graph or the
   worker's self-report substitute for independent functional checks.
4. Assess paired differences and uncertainty under predetermined finite
   stop criteria. An apparent saving only from unpreserved behavior,
   unmatched starts, omitted costs, or lower initial code size is not an
   isolated responsibility-fan-out effect. If any protected behavior breaks,
   stop that case and count the failure. Stop on unresolved external effects,
   unavailable baseline/evaluator or resource cap. If lower fan-out fails to
   reduce total paired cost with retained independent behavior, or any
   protected behavior regresses, the claimed gain is refuted for that
   comparison; inconclusive results establish no advantage. No automatic
   adoption even after a positive local test.

This is a **test design**, not a new trial authorization. Keep E07 unrun and
the existing backlog and peer research unchanged.

```text
researchStatus: experimentRequired
stopReason: concrete first boundary property and matched control identified; effectiveness needs a local comparison, not further literature in this archival step.
budgetUsed: previously reviewed abstract-level primary locators and separately authorized synthetic preparation; exact prior source/round/token counters and token-limit status unknown, no new retrieval, allocation or trial here.
remainingWork: independent owner review, Q001 baseline, separately authorized matched resource-capped E07 trial and independent evaluator before any maintenance-performance claim.
experimentProposals: refine existing E07 with responsibility fan-out and equivalent green starts; proposed/unrun, no backlog mutation.
followUpLeads: none.
allocationRequests: none; remaining question needs local comparative evidence.
```
