# Keep useful test inputs when the expected answer is suspect

[High-priority lead #171](https://github.com/That1Gunner560/BondaiHarness/issues/171) · 2026-12-31 · Task261231190240 · Owner scout · Base `d87279225f213a41f5cc9fc264715168f75f7d13`

**Recommendation.** Track the test input, the expected behavior and the source of that expectation separately. A generated input can expose a real defect even if the generated answer is wrong. Retain the input for review while withholding its authority to approve or reject a change.

## Evidence and limits

[OpenAI's SWE-bench Verified audit](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/) describes tests that imposed implementation details and tests that required additional behavior outside the issue. It examined a selected group of 138 problems that a model had trouble solving consistently. Its defect rates should not be applied to an arbitrary Bonsai suite. The direct evidence here supports an audit of test scope. The proposed provenance, repair and input-reuse checks below need their own evaluation. The attempted leads [A](https://arxiv.org/abs/2610.11835), [B](https://arxiv.org/abs/2610.30635) and [C](https://arxiv.org/abs/2608.05917) were inaccessible.

## One discriminating case

A synthetic requirement asks for the distinct integers in first-occurrence order. For the input [3, 1, 3, 2], the required result is [3, 1, 2]. A defective implementation sorts the values. A test writer copying its result records [1, 2, 3] and then rejects a correct repair. Preserve the input, record why the old expectation failed review and derive the answer independently from the stated rule.

Use two distinct valid implementations, one based on membership tracking and one based on first positions. Require both to pass. Then inject a sorter, an implementation retaining the last occurrence and one that drops a value. A check for uniqueness alone accepts all three. Add membership and first-occurrence order checks. Inputs outside the declared integer-list domain carry no invented expected result.

## Proposed decision matrix · E26/E27

| Failure mode | Comparison | When to withhold test authority |
| --- | --- | --- |
| Freezing an existing bug | Compare a snapshot of current output with a requirement-derived oracle. Run before and after the known repair. | The expectation tracks a confirmed defect or lacks independent support. |
| Hidden requirements | Link every assertion to a stated obligation, including error behavior and the allowed input domain. Challenge each extra condition. | A mandatory clause has no source. Keep it as a question or diagnostic. |
| Rejecting valid alternatives | Use multiple independently valid implementations and vary helper names, organization and allowed output representations. | A correct alternative fails for a detail the contract leaves open. |
| Weakening during repair | Keep the old assertion and its defect witnesses. Compare accepted and rejected examples before and after the edit. | A previously excluded, still-invalid result passes. A legitimate contract correction needs a separate recorded reason. |
| Indirect dependence | Trace data flowing into the expected side through fixtures, shared helpers, generated snapshots and mocks. Mutate the candidate while keeping the independent reference fixed. | The expected answer changes with the candidate or shares an unverified transformation. An unchanged result by itself cannot establish independence. |
| Useful input, bad label | Compare discarding the case with retaining it for re-labelling by a trusted example, independent implementation or necessary property. | If no source can resolve the expected outcome, keep the case exploratory. A necessary property cannot stand in for a complete answer. |
| Edge cases and modular oracles | Write preconditions, per-clause postconditions and unspecified cases before generation. Compare one monolithic check with separate predicate checks and a combined verdict. | A generated predicate silently fills a gap, misses a required clause or disagrees with the independent examples. |

**Decision criterion.** At equal review cost compare ordinary generation, generation with provenance checks, and the same checks plus input reuse. Hold out defect families and alternative implementations. Count valid repairs falsely rejected, invalid implementations accepted, defects uniquely caught by recovered inputs, unresolved cases and reviewer time. Keep unresolved cases visible in coverage totals. Reject improvements that come from weakening protected checks or shrinking the tested domain. This extends #51, #52, #63 and #162.

## Research handoff

researchStatus: experimentRequired

stopReason: The external evidence supports the scoped comparison. Applicability and effect size require local verification. The external read cap was reached. The single follow-up round was used.

budgetUsed: Owner scout, 4,000 estimated research tokens allowed. Actual usage and token ceiling status unknown. External reads 4/4 including repeats and failed access, follow-up rounds 1/1. Prior discovery usage recorded separately in the lead.

remainingWork: Establish independent requirements and labelled fixtures. Measure both incorrect rejections and missed defects at a matched review budget.

experimentProposals: [Experiment E26/E27](../../docs/experiments/backlog.md#e26e27--research-lead-171) — proposed and unrun. Requires a pinned baseline and separate authorization.

followUpLeads: None.

allocationRequests: None.
