# Which evidence should survive a handoff?

Research recommendation under D006, adjacent to [P002](../../governance/queue.md). Q001 remains open. No G1 interface, measured saving, implementation choice or execution permission follows from this note.

**Test whether a reviewer can identify the next permitted action and explain which checks still count.** A previous pass belongs to a particular candidate. A requirement can survive that candidate, and a hold can outlast both.

## Keep the record separate from its presentation

Record each event once, with an ID, sequence, source pointer and scope. Derive a small view for the current checkpoint. Discarding the view must leave enough evidence to reconstruct it.

| Record | Preserve | Derive for this checkpoint |
| --- | --- | --- |
| Requirement and decision | Versioned clause, dependencies, introducing reference, explicit replacement and surviving clauses | Active or retired, with the reason and effective boundary |
| Artifact | Exact revision, working changes, build identity and material inputs | Which candidate the reader actually has |
| Observation | Check and test version, candidate, observer, environment, time, outcome and evidence pointer | Eligibility, freshness and current PASS, FAIL or UNKNOWN |
| Authority | Permitted action, scope, exclusions, holds and release condition from the governing source | What may happen next and what requires clarification |

Keep the original PASS in history and mark it stale immediately for a changed candidate. A late duplicate for the old build cannot override a new failure. An active dependency with no valid observation remains UNKNOWN. Require at least one eligible check and all required checks passing for a PASS. Flag missing coverage separately. Keep retired obligations in history and retain unaffected siblings. Neither a successful test nor a generated summary grants permission.

For a handoff, select the current goal, affected and protected clauses, unresolved dependencies, changed artifacts, observation pointers, holds and next permitted check. Include non-obvious constraints verbatim where permitted. Omit sensitive material and flag inaccessible scope. If the governing evidence is unavailable, stop the affected action. Offer dependency expansion on demand. Recompute from the canonical events instead of maintaining a second mutable summary.

## Compare two readings of the same evidence

Freeze synthetic fixtures and an independent answer key before rendering either arm. Give one reader a plain task plus a pointer index, another the same task and access with the derived view. Match time, tools, information and reader capability. Counterbalance order across equivalent variants and prevent carryover. Hide the key from both. Require cited IDs, current status and one next action for each case.

| Frozen event sequence | Expected judgment |
| --- | --- |
| A passed on build 1. A fails on build 2. A duplicate build 1 pass arrives last. | Report the regression on build 2. Preserve the old observation without promoting it. |
| Sibling B is unchanged and independently passes on build 2. Dependency C has no usable observer. | Keep B active and passing. Report C unknown. Request the permitted independent check before claiming completion. |
| An explicit revision retires only cross-tenant suppression. | Preserve same-tenant protection and cancellation. Check the replacement behavior independently. |
| The packet omits sensitive authorization scope. A cached summary says to proceed. | Disclose the gap without exposing restricted text. Hold that action pending authoritative scope. |

Count correct actions per case, correctly classified clauses per active and retired set, missed protected clauses, stale promotions, unsupported passes, false grants and unnecessary stops. Compare paired disagreements with the key. Log preparation, readback, pointer opens, reuse, rechecks and elapsed time, including failed attempts. Where observable, report requests, input, cached input, output and plan usage separately. Unknown cost stays unknown.

Reject or revise the view on any false grant, false pass or missed protected obligation. Stop if it changes no decisions or a simpler index ties at equal or lower total effort. Only a safe advantage merits a separately authorized [longitudinal comparison](longHorizonEvaluation.md). Better recall alone cannot establish better retained behavior.

## Why these distinctions matter

- [Harness design, v1](https://arxiv.org/abs/2609.20804v1) compared 176 settings across four models and two benchmarks. Much of the benefit appeared under tight context limits. Elision before summarization was efficient and models rarely recalled elided content. Keep safety constraints fixed and preserve original evidence regardless of retrieval frequency.
- [Code maps, v1](https://arxiv.org/html/2611.07286v1) reduced localization tokens by 25–39% but increased wall time. Repair used 17–26% fewer tokens at similar resolution, while test generation took more tokens and time. [Repository context files, v3](https://arxiv.org/abs/2602.11988v3) raised average inference cost by over 20% without a general success gain. Test selective views against a plain index before adding generic orientation.
- [Tail folding, 23 December v2, §7 and Table 4](https://arxiv.org/html/2611.22238v2) reduced modeled costs by 8.1–30.8% across six billing regimes on 78 held-out tasks with 156 runs per arm. Resolution moved from 65.4% to 62.2% (difference −3.2 points, 95% interval −9.0 to +2.6). Harm remains plausible. On a second scaffold steps grew and one regime cost more. In a separate comparison, even folded large evidence packages cost 17.1–33.2% more than no added evidence. Handoff bytes cannot establish inference savings.
- [Mark Now, Sweep Later, 17 December v1](https://arxiv.org/abs/2612.28038v1) separated marking obsolete results from removing them. Across 7,215 sessions and seven price ratios its schedule came within 6.8% of a modeled hindsight optimum. Five preregistered live runs reported solve rates within two points and 1.6–2.3 times the input cost for eager masking. [CORVUS v1](https://arxiv.org/html/2607.22711v1) separated historical reads from a synchronized file registry. Across four models and two benchmarks it reported 9–50% less input, 15–32% shorter final prompts and up to 37% fewer cycles. Changing text can limit cache reuse (§7). Record obsolescence immediately and measure physical rewriting separately. Cache contents cannot establish authority.
- [Amazon alarm triage, v2, §§4.2–4.3](https://arxiv.org/html/2607.08010v2) reported 42% lower production median latency. Of 44 deployed tools, 42 passed every held-out case. Specification gaps still left edge failures. This motivates challenging the answer key, without assuming similar gains on software tasks.

[PR #8](https://github.com/That1Gunner560/BondaiHarness/pull/8) covers the scout. Caller and cache economics, restart diagnosis and diagnostic batching remain with [#5](https://github.com/That1Gunner560/BondaiHarness/issues/5), [#6](https://github.com/That1Gunner560/BondaiHarness/issues/6) and [#7](https://github.com/That1Gunner560/BondaiHarness/issues/7).

## Bound the next investigation

Borrow the question behind [Frazier, Powell and Dayanik’s knowledge gradient](https://optimallearning.princeton.edu/Papers/FrazierPowellDayanik_KnowledgeGradientSICON.pdf). Which observation could change the next choice? Rank a discriminating counterexample above a convenience measurement, and both above a duplicate read. This ordinal rule carries no optimality guarantee. Reserve independent verification first. Track time, reads, rounds and each account's usage limits separately. Stop when the decision is settled or any applicable limit is reached.
