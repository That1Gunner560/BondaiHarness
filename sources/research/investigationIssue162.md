# Separate grading drift from benchmark familiarity

[High-priority lead #162](https://github.com/That1Gunner560/BondaiHarness/issues/162) · 2026-12-31 · Task261231042602 · Owner scout recovery

Original base `80892d4d5fef73e49ae9b3b7a815e8ecc41218d6` · Reconciled against `6e6b22dbb1c9fa8bbb1ea7afdcabc80e56fa651b`. Independent review after the interruption. No prior private draft was available for verification.

**Decision.** Establish that the same candidate receives the same verdict under a pinned evaluation environment before attributing a score change to the harness. Then measure what the model can predict from the issue alone. These checks address different failure modes and need separate results.

## Source boundaries

- [Inspect evaluation logs](https://inspect.aisi.org.uk/eval-logs.html) distinguish execution status, plan, sample outputs, scores, reductions and usage. The log format is a useful starting point. Its existence does not establish that every external dependency is fixed.
- The [SLSA provenance model](https://slsa.dev/spec/v1.2/build-provenance) separates the execution definition, parameters, resolved dependencies and run details. This is an analogy for evaluator provenance. The suggested [grader-specific paper](https://arxiv.org/abs/2612.25276) could not be accessed, so its claimed wrapper effects remain unverified.
- [The SWE-Bench Illusion](https://arxiv.org/abs/2506.12286) studies file identification from the issue alone and function reproduction with additional file context. Only the first diagnostic is prompt-only. The paper motivates a familiarity check. An accurate guess does not prove training exposure.

## A. Grader control · E26

Create a manifest for each scored output with four groups of information.

| Group | Record |
| --- | --- |
| Subject | Benchmark revision, task and split, candidate tree, submitted output, expected artifact and test-set identity |
| Evaluation path | Scorer code, wrappers, command and arguments, input extraction, normalization, comparison rules, retry and timeout treatment, reducer parameters |
| Environment | Runtime and image identity, resolved dependencies, locale, permitted environment settings, network and sandbox assumptions, judge model and rubric version when used |
| Outcome | Raw observation reference, terminal status, score, per-sample reason, run ID, retries and missing fields |

Keep credentials and private payloads outside the manifest. If a dependency cannot be observed, mark the evidence incomplete. Do not pool changed evaluator definitions by default.

**Counterexample.** A fixed exact-match scorer expects `42`. One wrapper preserves the candidate's final newline. A second removes it. The same scorer and output can now yield different decisions. The task contract must say whether the newline matters. Repeat with a malformed response and a timeout to check that normalization cannot turn either into a pass. Compare a scorer-only cache key with a manifest-bound key. The latter must invalidate a cached verdict when any relevant input changes. Require deterministic replay for deterministic graders. For model judges, measure disagreement on repeated blind grading and report uncertainty.

## B. Familiarity control · E26/E27

1. Freeze a task set and score a prompt-only arm with repository tools, retrieval, prior conversations and hidden solution material unavailable. Use a fixed number of ranked file guesses and score against independently accepted target paths. Flag issues containing literal paths, stack traces or answer fragments.
2. Repeat with explicit path cues removed while preserving meaning. Add matched fresh tasks from comparable repositories and a simple path-frequency baseline. Use unseen renamed or newly authored variants only after verifying that their intended behavior still matches. Renaming can itself increase difficulty.
3. Run any file-assisted reproduction arm separately. Evaluate full repository assistance on the same tasks using independent end-state checks. Keep model, effort, per-arm limits and scoring rules fixed. Report path accuracy, verified solution rate, cost and task-level uncertainty separately. A path guess and a working patch are different endpoints.
4. If prompt-only localization remains high after removing cues, stratify the main comparison by familiarity risk and repeat on fresh tasks. Compare each harness with its baseline within the same stratum. Avoid subtracting path accuracy from patch success or excluding tasks after seeing which harness won.

A weak prompt-only result cannot rule out memorization that requires repository cues. A strong result can reflect conventional filenames or task simplicity. Neither outcome establishes contamination alone. Give evaluator stability priority because an unstable grader can spoil every subsequent control. This refines #51 and #63.

## Research handoff

researchStatus: experimentRequired

stopReason: The external evidence supports the scoped comparison. Applicability and effect size require local verification. The recovery read cap was reached. The single follow-up round was used.

budgetUsed: Owner scout recovery pass, 4,000 estimated research tokens allowed. Actual usage and token ceiling status unknown. External reads 4/4 including repeats and failed access, follow-up rounds 1/1. Earlier interrupted usage and all-session totals unknown.

remainingWork: Pin grader inputs and independently reviewed targets, then distinguish deterministic drift, grader noise and familiarity risk on matched tasks.

experimentProposals: [Experiment E26/E27](../../docs/experiments/backlog.md#e26e27--research-lead-162) — proposed and unrun. Requires a pinned baseline and separate authorization.

followUpLeads: None.

allocationRequests: None.
