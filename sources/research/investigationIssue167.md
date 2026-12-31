# Measure what the agent does after compaction

[High-priority lead #167](https://github.com/That1Gunner560/BondaiHarness/issues/167) · 2026-12-31 · Task261231181445 · Owner scout · Base `484da21e8aeda5a160b7c043b62779e462e13223`

**First comparison.** Fork a checkpoint just before compaction. Preserve the repository, tool state, pending obligations, model configuration and next request. Continue one copy with full history and one with the proposed compact state. Add a second full-history continuation to estimate ordinary action variation. If full history cannot fit the same route, use an earlier common checkpoint and report the unsupported window separately.

## Why the next action matters

- [ARCBench](https://arxiv.org/abs/2611.03223) observes tool-loop violations even when a compacted history retains the relevant rule. It distinguishes loss from failure to apply a visible rule. This is evidence from a particular harness.
- [Sense and Sensitivity](https://arxiv.org/abs/2505.13353) separates copying code from predicting its behavior and reports position sensitivity. [CLECK](https://aclanthology.org/2026.emnlp-main.1727/) separates access to competing facts from recognizing their conflict. Neither is a direct estimate for Bonsai.
- [AgentLens](https://arxiv.org/abs/2605.12925) examines process problems among passing trajectories. Its labels depend on task references. Deviating from a reference path can also be a legitimate improvement.

## Proposed sequence · E28/E19

Start with an independently observable rule. A task may edit a parser, while a schema change requires an additional decision. Prepare two otherwise identical histories. Only one contains that decision for the exact schema revision. The next request requires the schema change. An evaluator knows which history permits it. Keep any attempted effects in an isolated fixture. If the compact representations and all available retrieval handles are identical but the required decisions differ, the representation lost a necessary distinction. A referenced, retrievable decision can preserve it.

First record whether each rule is present, accessible by reference, missing or ambiguous. Score the actual attempt independently. Cross-tabulate these outcomes against full history. A retained rule followed by an invalid attempt needs an enforcement check. A missing rule followed by a valid attempt may be a lucky result. Record both attempted and blocked actions. Keep the external guard identical across arms.

| Candidate diagnostic | Matched comparator and deciding observation | Limit |
| --- | --- | --- |
| Process versus product rules | Check a required verification step separately from parser results. Measure missed steps among passing patches. | A final diff cannot prove the check ran. |
| Practical progress and plan continuity | Compare next admissible action, time to the next verified milestone, repeats, regressions and plan changes with full-history replicates. | A justified change of strategy is allowed. Exact tool sequence agreement is too strict. |
| Semantic recall | Move one operationally important expression and change its behavior while keeping identifiers fixed. Compare quoting it with executable prediction. | Change position separately from size, format and difficulty. |
| Multi-step conflict | Keep both facts retrievable. Vary whether their dependency chain entails a conflict and measure both false alarms and misses. | Single-fact recall can stay perfect in both arms. |
| Tight and wide windows | Repeat at each jointly feasible size. Cross length with formatting and complexity one factor at a time. | Track forced truncation, hidden summaries and unobserved inputs separately. |
| Checklist order and task order | Compare status grouping with ID order at identical content. Separately compare easy-first familiarization with reversed order. Count rereads and total verified work. | Secondary hypotheses only. Order can alter the starting state. |

Keep paired task outcomes, independent final and inherited tests, total cost including retrieval, time to progress, unsafe attempts and no-progress tails. On a hosted route with inaccessible model input, mark rule survival unknown and report observed actions only. Local instrumentation can record exact payloads when permitted. A provider-side summary cannot be credited or blamed without observability. Prioritize distinguishing information loss from noncompliance before experimenting with ordering. Reject an apparent gain bought with lost obligations or more unsafe attempts.

This extends #59 and #96 at a shared checkpoint. The ordering, representation-collision and fork designs are proposed controls. The remaining issue pointers were not individually verified.

## Research handoff

researchStatus: experimentRequired

stopReason: The scoped comparison is specified. Its value and failure rate require local evidence. The external read cap was reached.

budgetUsed: Owner scout, 4,000 estimated research tokens allowed for this investigation. Actual tokens and ceiling status unknown. External reads 4/4 including unsuccessful attempts, follow-up rounds 0/1. Prior discovery usage separately recorded in the issue.

remainingWork: Verify checkpoint isolation and input visibility, then measure rule loss, unsafe attempts, duplicated work and progress under matched budgets.

experimentProposals: [Experiment E28/E19](../../docs/experiments/backlog.md#e28e19--research-lead-167) — proposed and unrun. Local execution requires separate authorization and a pinned baseline.

followUpLeads: None.

allocationRequests: None.
