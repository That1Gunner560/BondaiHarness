# Use legal prefixes and successful runs to locate recurring failures

[High-priority lead #181](https://github.com/That1Gunner560/BondaiHarness/issues/181) · 2026-12-31 · Task261231193039 · Owner scout · Base `5f0df3f24b7c123f19a981aadb81dd90b31a123b`

**Recommendation.** First determine whether the observed run can still finish legally. Then compare failed runs with compatible successes and rank the earliest meaningful differences. Use the whole trace collection to decide which differences merit investigation. A discrepancy with one successful run is only a clue.

## Evidence and limits

- The [prefix-alignment paper](https://link.springer.com/article/10.1007/s41060-017-0078-6) identifies a method for online conformance checking. The DOI failed to open directly and only the publisher listing and opening abstract were available through search. The check below is an independent bounded design. No complexity or accuracy claim is inferred from that listing.
- [Kairux](https://www.usenix.org/publications/loginonline/kairux-distributed-system-fault-localization-based-inflection-point) proposes finding the failure divergence from a successful execution sharing the longest prefix. It discusses the impracticality of enumerating every success and uses selected executions from tests. Its setting is Java distributed systems. The nearest available success may differ for innocent reasons in an agent workflow.
- [Coding Agents are Strong Prompt Optimizers](https://arxiv.org/abs/2609.26261) describes using code to analyze static trajectory collections and inspect representative cases before proposing prompt changes. That supports offline triage. A frequent failure may originate in a tool, stale state or the evaluator rather than the prompt.

## Proposed checks · E30/E20

| Stage | Minimal comparison | Acceptance test and boundary |
| --- | --- | --- |
| Prefix validity | Compare matching one completed reference with the set of authorized states reachable after the observed events. Permit independent event orderings where the contract allows them. | A valid unfinished branch remains pending. A contradiction with complete evidence is a violation. A missing observation, unmodelled transition or exceeded search bound is unknown. Only a terminal state with discharged obligations can pass. |
| Nearest success | Within the same task family, starting revision, permissions, available tools and relevant state, compare random compatible successes with those sharing the longest meaningful prefix. | Keep ties and record absent support. Compare state changes and argument meaning as well as event names. Match causal dependencies and scheduler batches before using wall-clock order. |
| Corpus triage | Compare ordinary review of a few failures with a deterministic scan of all eligible runs. Group by obligation, state transition and suspected cause. | Count independent tasks as well as attempts. Report the failure fraction among runs that reached the state and compare with successes. Expose missing logs, censoring and concentration in one task family. |
| Causal confirmation | From a verified checkpoint compare the original continuation with one targeted intervention and an unchanged control. | Check whether the fault disappears while other protected behavior remains. Without a restorable state, report a candidate localization only. |

**Example.** A candidate must pass both a type check and a behavior check after the last edit. Either order is allowed. A trace ending after the behavior check is a legal prefix even if the reference starts with types. A later edit invalidates that earlier receipt. If the worker runs types and then publishes without repeating the behavior check, the publication is the first proven breach, assuming complete evidence.

A closely matching successful run may recheck behavior after the edit. Rank the missing invalidation or missing recheck as hypotheses. The edit itself may have been necessary. A second compatible success that never made the edit can expose a different repair path. If the trace is missing a segment where a test might have run, the host should withhold an affirmative verdict and seek the receipt.

**Minimum panel.** Include both legal orders, an optional diagnostic, a repeated tool call, an invalidated result, an incomplete trace and a genuine premature publication. Preserve exact caller, tool effects, revision and evidence links in the underlying record. Normalize incidental IDs only for matching. Summaries must not hide a change of subject or authority. Separate independent task families for development and validation.

Measure false alarms on legal prefixes, missed violations, top-k localization against independently labelled defects, unknown rate, verified rescue per follow-up call, scan cost and time to diagnosis. Prioritize common, consequential, well-supported problems. Route weakly supported differences to evidence collection before changing prompts. This extends #44, #56, #163 and #172. No trace mining or intervention was run.

## Research handoff

researchStatus: experimentRequired

stopReason: The external review supports a bounded comparison. Transfer to Bonsai requires local evidence. The external read cap was reached. The follow-up round was used.

budgetUsed: Owner scout, 4,000 estimated research tokens allowed. Actual tokens and ceiling status unknown. External reads 4/4 including repeats and failed attempts, follow-up rounds 1/1. Prior discovery usage recorded separately in the issue.

remainingWork: Check workflow and trace coverage, classify pending versus unknown outcomes, and measure localization against independent fault labels before assigning cause.

experimentProposals: [Experiment E30/E20](../../docs/experiments/backlog.md#e30e20--research-lead-181) — proposed and unrun. A pinned baseline and separate authorization are required.

followUpLeads: None.

allocationRequests: None.
