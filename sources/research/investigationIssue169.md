# Check tool effects and give verifiable repair options

[High-priority lead #169](https://github.com/That1Gunner560/BondaiHarness/issues/169) · 2026-12-31 · Task261231181445 · Owner scout · Base `484da21e8aeda5a160b7c043b62779e462e13223`

**Recommendation.** First distinguish command acceptance from the effect requested. For a rejected operation, return currently admissible choices only when an independent validator can derive them from the active contract and permitted state. A suggestion never grants authority. Recheck the selected action when it executes.

[VeriHarness](https://arxiv.org/abs/2607.14167) compared feedback variants in paired TextWorld games. Its abstract reports that supplying admissible alternatives accounted for much of the observed benefit and that equivalent prose performed similarly to a keyed record. Small models in a constrained game do not settle performance on open-ended coding tools. The [receipt](https://arxiv.org/abs/2611.01930), [parser](https://arxiv.org/abs/2608.13547) and [semantic fault](https://arxiv.org/abs/2612.40769) pointers were inaccessible. Other suggested mechanisms below are proposed controls, with no verified effect estimates.

## First fixture · E31 and E30

Use a disposable, deterministic tool double with a known file revision and independently readable end state. Ask it to update one key while retaining its sibling. Return success but leave both keys untouched. Then try changing the wrong key, a genuinely successful update, an already-correct value, and a timeout after a successful write. An already-correct state may satisfy an idempotent goal without proving a new write occurred. If completion is ambiguous, observe the state and operation receipt before deciding to retry. Suppress automatic repetition of an unresolved non-idempotent effect.

| Method | Minimal comparison | Acceptance test and limitation |
| --- | --- | --- |
| Candidate contracts | Compare documentation alone with hypotheses learned from paired traces, holding tool version fixed. | Test each predicted precondition with a counterexample and valid control on held-out states. Correlation cannot establish a permission or required condition. |
| Effect receipt | Compare exit status alone with the before/after predicate and an attempt-bound receipt. | Detect no-op and wrong-target success, avoid duplicate changes after timeout. Mark an unobservable effect unknown. |
| Wrapper parsing | Run a benign argument-echo fixture directly and through the wrapper with identical intended arguments. Include spaces, quotes and empty values. | Compare argument arrays and final state. Distinguish invocation errors from downstream tool errors. Hosted routes may hide this boundary. |
| Executable identity | Compare the displayed command with the resolved executable or function, version, working directory and search scope. | Simulate two implementations of the same command with different file scopes. Flag a mismatch before attributing different results to the model. |
| Repair information | Compare raw error, location plus actual value, and the same fields plus valid alternatives. Match call caps and compare prose with structured forms carrying equal facts. | Score independent success, invalid retries, extra tokens and latency. Reject stale, hidden or unauthorized suggestions. For open-ended values, give a checkable constraint instead of guessing an exhaustive list. |
| Prerequisite discovery | Compare broad tool search with retrieval by the missing input type and expected effect. | Place a plausible but wrong producer beside a valid one. Measure correct provider selection separately from argument construction. |
| Failure propagation | Compare terminal error labels with a trace of injection, first affected consumer, detection and intervention. | Show that the check runs before the affected effect. A later warning only diagnoses the error. |
| Semantic faults | Separately remove a field, malform it and substitute a well-formed wrong value. Compare schema-only with an independent state oracle. | Count escaped faults by class and false blocks on valid controls. A second parser of the same response is not independent evidence. |

Keep workload, calls, permissions and acceptance checks fixed. Extend #57, #68 and #69 one comparison at a time. A repair win requires more verified completions within budget and no extra protected violations. If the adapter cannot inspect the final state or bind the receipt to an attempt, report that limitation. Start with the no-op test before richer feedback so a misleading success signal cannot inflate the repair score.

## Research handoff

researchStatus: experimentRequired

stopReason: The scoped comparison is specified. Its value and failure rate require local evidence. The external read cap was reached.

budgetUsed: Owner scout, 4,000 estimated research tokens allowed for this investigation. Actual tokens and ceiling status unknown. External reads 4/4 including unsuccessful attempts, follow-up rounds 0/1. Prior discovery usage separately recorded in the issue.

remainingWork: Establish an independent state oracle and a permission-aware validator. Test no-op detection before estimating repair gains.

experimentProposals: [Experiment E31/E30](../../docs/experiments/backlog.md#e31e30--research-lead-169) — proposed and unrun. Local execution requires separate authorization and a pinned baseline.

followUpLeads: None.

allocationRequests: None.
