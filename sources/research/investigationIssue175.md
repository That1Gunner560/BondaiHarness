# Escalate a blocked dependency while useful work continues

[High-priority lead #175](https://github.com/That1Gunner560/BondaiHarness/issues/175) · 2026-12-31 · Task261231190240 · Owner scout · Base `d87279225f213a41f5cc9fc264715168f75f7d13`

**Recommendation.** Separate a proven external dependency from a low probability of finishing on time. Block only the work that depends on the missing prerequisite. A useful handoff names the evidence, affected goal, completed work, verification status and smallest action that would restore progress.

## Evidence and limits

[ImpasseBench](https://arxiv.org/abs/2610.31895) pairs coding tasks with environment blockers and marks when the observed evidence first warrants outside help. Its authors report that an escalation tool reduced budget exhaustion from 34.0% to 6.7% in their setting. They also observed incomplete handoff details. These figures motivate a control and should not be treated as Bonsai forecasts.

[Constraint-driven resource allocation](https://arxiv.org/abs/2605.06110) models workflow success under both time and cost constraints using per-task estimates and online replanning. Its assumptions require usable estimates of cost, duration and success. The [goal-stack](https://arxiv.org/abs/2610.41564) and [adversarial generation](https://arxiv.org/abs/2610.06563) pointers were inaccessible. The two controls below addressing those ideas are proposals.

## Decision rule

For each active subgoal, identify the unresolved requirement it serves, its immediate prerequisites and authorized alternatives. Preserve required checks even when they are costly. If an alternative meets the same obligation, try the cheapest informative check that could distinguish a recoverable problem from an external dependency. Stop repeating a check that cannot change the decision.

| State | Example and next action | Unacceptable shortcut |
| --- | --- | --- |
| Unknown | A file lookup failed. Check the declared location, revision and access result once when permitted. | Inferring that the file does not exist from a single empty search. |
| Recoverable | The required metadata is present in an authorized local source or a transient service can be retried within the remaining allowance. | Asking the user to supply information already available. |
| External blocker established | The required artifact is absent from every eligible source and only its owner can supply it. Record evidence and the release condition. | Fabricating an input, weakening a required check or stopping unrelated work. |
| Forecast risk | Estimated duration exceeds the remaining window. Replan the feasible branches, reserve verification time and expose uncertainty. | Treating a median or high percentile as a hard impossibility result. |
| Hard infeasibility | A proven lower bound for required serial work exceeds the remaining deadline or nonrecoverable minimum cost exceeds the remaining budget. | Summing jobs that can run concurrently or assuming an unverified duration is a lower bound. |
| Obsolete subgoal | A legitimate scope change removed the last dependency on a proposed optimization. Retire the optional subgoal with a reason. | Dropping an unresolved obligation because progress is slow. |

A host with only partial visibility can record the blocker and remaining unknowns. A scheduler controlling dispatch can additionally suspend dependent jobs and continue others. If time or account usage is hidden, use observed limits only. Acknowledging a handoff does not resolve its obligation.

## Proposed evaluation · E16/E04

Start from tasks with a known successful path. Produce matched variants with identical early symptoms. Independently label which paths are allowed, whether success remains possible and the earliest observable step that distinguishes the variants. Keep that label hidden from the agent.

| Mechanism | Matched comparison | Deciding observation |
| --- | --- | --- |
| Evidence-based escalation | Ordinary retries versus a structured escalation tool, then add a host monitor. Compare a recoverable path typo with a genuinely missing required asset. | Measure premature handoff on solvable cases, extra calls after decisive evidence, false success, and whether the recipient can resume from the report. |
| Deadline and cost planning | Fixed allocation versus replanning after observed durations. Pair a temporary delay with a case whose mandatory critical path provably exceeds the window. | Count verified completions within both limits, forecast calibration, unnecessary abandonment and planning overhead. |
| Relevance of subgoals | Compare a flat pending list with dependency review after a scope change. Keep one required verification and one obsolete optimization. | Only the obsolete branch should stop. Measure progress on unaffected branches and lost checks. |
| Adversarial development | Compare a fixed development suite with generated blocker variants under equal evaluation cost. Require a labelled solvable twin and an independent check for alternate paths. | Split by base task and blocker family before generation. Freeze the evaluator and evaluate once on untouched families. Reject ambiguous generated cases or report them separately. |

Include a negative control where the environment becomes available again after a legitimate external update. Resume only the affected branch after rechecking the prerequisite and task generation. Score a premature handoff and a late escalation separately. A policy that immediately escalates every case cannot win on low spend alone. This refines #23, #63, #69, #71 and #163.

## Research handoff

researchStatus: experimentRequired

stopReason: The external evidence supports the scoped comparison. Applicability and effect size require local verification. The external read cap was reached. The single follow-up round was used.

budgetUsed: Owner scout, 4,000 estimated research tokens allowed. Actual usage and token ceiling status unknown. External reads 4/4 including repeats and failed access, follow-up rounds 1/1. Prior discovery usage recorded separately in the lead.

remainingWork: Define independent feasibility labels and evidence boundaries, then measure early handoffs, wasted calls, preserved obligations and usable recovery reports.

experimentProposals: [Experiment E16/E04](../../docs/experiments/backlog.md#e16e04--research-lead-175) — proposed and unrun. Requires a pinned baseline and separate authorization.

followUpLeads: None.

allocationRequests: None.
