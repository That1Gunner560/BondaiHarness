# Compile task obligations and check the compiler independently

[High-priority lead #159](https://github.com/That1Gunner560/BondaiHarness/issues/159) · 2026-12-31 · Task261231042602 · Owner scout recovery

Original base `80892d4d5fef73e49ae9b3b7a815e8ecc41218d6` · Reconciled against `6e6b22dbb1c9fa8bbb1ea7afdcabc80e56fa651b`. Independent review after the interruption. No prior private draft was available for verification.

**Proposed first step.** For one already approved rule, produce a task-specific predicate plus a list of evidence it may read. Run both the original policy and the specialized check in an offline comparison. Keep the original decision path authoritative. Natural-language interpretation and changing the rule are outside this optimization.

## Evidence

- The [Open Policy Agent Compile API](https://www.openpolicyagent.org/docs/rest-api#compile-api) can evaluate a query with selected unknowns and return remaining conditions. Its examples distinguish an undefined result from a query that has no remaining conditions. A caller that collapses both to the same empty list can reverse a decision.
- [Viper's self-framing assertions](https://viper.ethz.ch/tutorial/permissions-self-framing.html) require access to the locations used by an assertion and respect evaluation order. This motivates checking the reads of guards themselves. It does not certify a host file or tool policy.
- [Spec-Harness](https://arxiv.org/abs/2604.00280) describes testing both sides of a contract for excessive and insufficient constraints using symbolic checks and mutations. Its JML setting supplies a test strategy. Passing a verifier alone does not establish that the formal rule expresses the owner's intent.

## Worked example

Consider a fixture in which changing a public interface requires a scoped approval and a passing compatibility test for the candidate revision. A private implementation change still has its ordinary checks. Pin the rule version and target repository. Keep the actual diff, interface classification, authority, expiry, candidate and test receipt dynamic.

A classifier returning “unknown” must not discharge the interface obligation. Read the classification evidence first. If an interface is touched, require the scoped decision and a receipt bound to the same revision, predicate and test set. A receipt for a different candidate cannot substitute. Re-evaluate at the effect boundary if the candidate, source of authority or observed evidence changes. Missing information leaves the protected action pending.

## Methods and minimum checks · E15/E25

The evidence column identifies direct mechanisms, transferred techniques and proposed controls. No performance improvement is assumed.

| Method | Host comparison and rejection condition | Evidence |
| --- | --- | --- |
| Global rules, task specialization and incremental reuse | Partially evaluate stable facts, keep a residual predicate for unknowns. Compare with full evaluation after every changed dependency. Invalidate on policy, compiler, input schema or scope changes. | OPA mechanism, reuse proposed |
| One versioned declaration across phases | Link preflight, authorization, execution conditions and durable follow-up checks by rule ID and version. Intentionally remove a phase and require a coverage error. | Proposed |
| Read set and context completeness | Derive possible reads from the typed expression, including guard and postcondition reads. Check permitted sources before reading, then log actual reads. Exercise both branches with one source missing. Use full authorized evaluation for unresolved dynamic lookups. | Viper analogy |
| Artifact boundaries and per-instruction verification | Keep editable, inspect-only, must-produce and protected paths distinct. Test an unauthorized edit, a missing required output and an allowed inspection. Give each instruction a check or an explicit unverified status. | Proposed |
| Cheap checks, receipts and fidelity | Derive a cheap necessary condition from a protected test. Bind evidence to predicate version, subject, test identity and result. Swap a receipt or weaken the condition to always true. Require an independently authored case to expose false acceptance. Never substitute a necessary check for the full test. | Spec-Harness analogy |
| Rule changes, scenario links and code maps | Invalidate linked scenarios, tests and code mappings when a rule changes. Mutate one requirement at a time and inspect which assertions actually change outcomes. Execution coverage alone cannot establish that a test detects the change. | Proposed |
| Preconditions and postconditions | Test allowed versus forbidden inputs, then valid versus invalid outputs on admissible inputs. Count each false rejection and false acceptance separately. | Spec-Harness technique |
| Refinement and reuse | Eliminate a duplicate check only with an established implication under the same assumptions, timing and scope. Keep both source IDs. A stronger precondition may exclude valid cases. | Proposed |
| Coding standards and structural checks | Generate linter configuration from approved, executable clauses. Check compliant and violating examples and tool versions. When execution is unavailable mutate the structure, flag the result as structural only and retain the behavioral obligation. | Proposed |

**Deciding test.** Hold the oracle independent of the compiler. Compare hand-labelled decisions, full-policy decisions and specialized decisions, including stale evidence, a missing guard dependency, valid alternative implementations and a deliberately weak predicate. Reject any newly allowed violation, newly blocked valid case or silently omitted requirement. A shared parser bug can fool both evaluation paths, which is why the independently labelled cases matter. Measure compilation, invalidation, read volume and end-to-end decision latency, including the cost of falling back. Small or volatile policies may favor full evaluation.

This extends #20, #50, #51, #53, #63 and #79. The remaining issue pointers were not individually verified.

## Research handoff

researchStatus: experimentRequired

stopReason: The external evidence supports the scoped comparison. Applicability and effect size require local verification. The recovery read cap was reached. The single follow-up round was used.

budgetUsed: Owner scout recovery pass, 4,000 estimated research tokens allowed. Actual usage and token ceiling status unknown. External reads 4/4 including repeats and failed access, follow-up rounds 1/1. Earlier interrupted usage and all-session totals unknown.

remainingWork: Choose one approved rule with a reliable independent oracle and measure agreement and overhead before allowing any specialized decision.

experimentProposals: [Experiment E15/E25](../../docs/experiments/backlog.md#e15e25--research-lead-159) — proposed and unrun. Requires a pinned baseline and separate authorization.

followUpLeads: None.

allocationRequests: None.
