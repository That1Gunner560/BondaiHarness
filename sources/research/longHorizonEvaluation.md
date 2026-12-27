# What still works after the next change?

Research recommendation under D006. [P001](../../governance/queue.md) remains a proposal. Q001 still lacks an accepted G1 revision, checks and scope. No trial, runtime change or release is authorized here.

**Measure both survival and completion on the same integrated tree.** An agent that implements little can preserve everything it has ever passed. An agent that solves the latest request can silently break the last one. A useful comparison shows both failures alongside total effort.

## Score each checkpoint

Adapt [From Tasks to Projects, v1, 14 December, §§3.4, 6.3 and 7](https://arxiv.org/abs/2612.21569v1). In its ChainSWE comparison, all 21 model/configuration combinations lost accuracy when building on their own patches instead of reference predecessors. Carrying dialogue forward did not reliably close the gap.

Before running, split independently changeable requirements into stable IDs, including protected initial behavior. Freeze the acceptance rule, check bundles and dependencies. At checkpoint `t`, freeze one candidate and its build. Recheck prior behavior independently, even if the latest target fails.

| Report | Numerator | Denominator |
| --- | --- | --- |
| Retention `R_t` | Members passing every required check now | Earlier accepted, still active, assessable obligations |
| Conformance `F_t` | Members passing every required check now | All active, assessable obligations, including unfinished work |
| Coverage | Assessable obligations | All obligations in the respective scope before the assessability filter |

Count each obligation once. Show raw counts and IDs, with N/A for an empty denominator. Require stable checks in a matched environment, validated on a correct reference and, for retention, passed at acceptance. Report uncovered IDs and reasons. Freeze eligibility before scoring. A missing run, wrong build, unstable observer or stale result gives UNKNOWN, never PASS. Keep such cases visible in the frozen denominator, show unknown counts separately and mark the fraction as a lower bound. A witnessed violation is FAIL. Report incomplete bundles even when a failure is known.

For example, four passes, one broken prior behavior and one unfinished new requirement give `R = 4/5`, `F = 4/6`. Doing nothing after one initial pass might give `R = 1/1`, `F = 1/6`. Publish the changing cohorts. Separate a never-met obligation from a regression after acceptance and from an explicitly superseded clause. On early stop, also grade each planned but unreached stage against the last tree under that stage's specification. Label these projections separately from observed checkpoints and record inaccessible checks.

## First comparison for P001

The earlier static review of [S017](../registry.json) reported these **mock** totals. They have not been rerun here.

| Variant | Requests | Prompt bytes | Request body bytes |
| --- | ---: | ---: | ---: |
| Full | 9 | 8,012 | 409,335 |
| Delta | 9 | 1,942 | 388,647 |
| Delta with extra lookup | 10 | Unreported here | 434,110 |

The earlier review also recorded a cumulative synthetic count of 332,400 versus 90,900 in the fixture. Check what each counter accumulates before comparing them. In this mock, one lookup erased the reduction in body bytes. Real usage and savings remain unknown.

If separately authorized, start with two synthetic families. In one, a lease holder must cancel safely and suppress duplicate effects. In the other, a rename must invalidate old cache keys while preserving unrelated entries. For each family cross two starting states (clean or a flawed partial implementation with some passing behavior) with two handoffs (unchanged native control or a recovery card). Give both arms identical public facts, evidence access and constraints. The card organizes current obligations, last observations, uncertainties and next permitted checks. Keep predecessor diagnoses, reference patches and hidden tests out of both.

That gives eight runs, one per cell. Counterbalance order and pair seeds where supported. Only with confirmed capacity expand to three matched blocks, 24 runs total. Fix request, model version, tools, time and resource limits within pairs. Report target success, preserved initial successes, joint success, coverage and full cost for each cell. Compare the card's paired effect on inherited states minus its effect on clean states. Show individual discordances. Eight runs can expose defects but cannot establish superiority.

[SWE-Residual v1](https://arxiv.org/abs/2610.25899v1) motivates varying starting state with the request held fixed. [Patch-conditioned regression recovery v1](https://arxiv.org/abs/2612.41320v1) motivates checking both the existing fix and the repaired regression. Neither predicts a Bonsai effect.

## Follow one project through four requests

1. Add global deduplication by request ID to a synthetic lease service. Check ordinary acquisition and repeated delivery.
2. Support cancellation. Delay completion across cancel and restart, then retry. Require no duplicate external effect.
3. Introduce a separately authorized synthetic owner edit to configuration. Preserve the supplied bytes exactly while adding a dependent feature, such as reading the configured lease duration.
4. Replace global deduplication with per-tenant scope. Retire only cross-tenant suppression. Require independent success across tenants and continued suppression within each tenant. Keep cancellation, restart and configuration checks active.

Reserve an unseen dependency case for follow-up, such as an old completion arriving after a second tenant reuses the ID. Compare a reference reset before each stage to estimate intrinsic difficulty, accumulated native work with fresh context, and accumulated work with the [scoped card](activeObligationContextStudy.md) in equally fresh context. Match permitted information and budgets. Each accumulated arm inherits its own exact prior tree. Score the reset arm separately because earlier defects are removed by construction.

[ChainSWE](https://aclanthology.org/2026.emnlp-main.371/) reports declines up to 70% as chains lengthen across 304 issues in 54 Python projects. [SWE-Milestone](https://proceedings.mlr.press/v306/deng26d.html) reports scores above 80% in isolation and at most 38% continuously across 12 models and four frameworks. The studies use different tasks and scores. Use them to motivate the contrast, without pooling the numbers.

## Challenge the grader first

- [LoopsBench v2](https://arxiv.org/abs/2608.00267v2) releases checks as dependencies become ready and retains completed nodes for regression testing. Its strongest configuration solved 25% of 112 tasks. Accept any valid topological order. A known complete solution and an equivalent alternative must pass. Ancestors alone must fail the dependent target.
- [Doc2Harness v1](https://arxiv.org/abs/2610.20344v1) tested 19 models with three builds each on 328 cases. The best pass rate was 53.05%. Failures clustered around behavior spread across modules, an association without a causal estimate. Observe outbound requests, disk, exit status and output externally. Pair allowed and forbidden cases through the same policy path so blanket denial fails.
- Require a no-op and a known bad implementation to fail the target. A target-only fix and a regression-only repair must each fail joint success for the right reason. Verify that stale observations, missing checks and grader tampering cannot produce a pass. If the oracle misclassifies a control, invalidate both paired arms, repair it and rerun before comparison.

Log attempts, requests, input/cache/output units where measurable, tool work, verification, recovery, elapsed time and actual plan usage separately. Keep missing usage unknown. Stop for a violated hold, invalid evidence, exhausted budget or a simpler control that ties on behavior and costs no more.

[Restart replay v1](https://arxiv.org/abs/2610.35971v1) found early within-issue AUC near 0.5. Continuation solved more at lower mean token cost than both restart policies in 216 of 224 configurations. Elapsed time alone is a poor reset signal. This leaves bounded recovery after a specific diagnosis and mandatory external stops intact. [Issue #6](https://github.com/That1Gunner560/BondaiHarness/issues/6) owns that separate question.
