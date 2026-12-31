# Keep incomplete trace evidence distinct from a pass

[High-priority lead #168](https://github.com/That1Gunner560/BondaiHarness/issues/168) · 2026-12-31 · Task261231181445 · Owner scout · Base `484da21e8aeda5a160b7c043b62779e462e13223`

**Recommendation.** Give each monitored obligation an explicit scope and a three-way verdict. For example, “this attempt received its matching verification before publication” is different from “every future attempt will be verified.” The latter cannot generally be certified from a clean prefix. Keep the verdict separate from the action gate. An unresolved required check does not authorize a protected effect.

## Evidence and proposed transfer

| Mechanism and source | Proposed boundary | Cost or failure mode |
| --- | --- | --- |
| [Bauer, Leucker and Schallhart, §III.C](https://staff.um.edu.mt/afra1/seminar/RV-LTL-TLTL.pdf) distinguish finite prefixes where all, no or only some continuations satisfy a formula. | Hold open obligations as inconclusive while both outcomes remain possible. Finalize only on decisive evidence with the required observation coverage. | The semantics assume an observed prefix. A lossy or reordered log needs a separate completeness check. |
| [Explainable Online Monitoring](https://link.springer.com/chapter/10.1007/978-3-031-57246-3_16) presents event-by-event monitoring and checkable proof trees for a specified temporal logic fragment. | Track pending checks by attempt and generation. Store rule revision, ordered input references, event coverage and a compact witness or counterexample. Independently replay it against the pinned raw stream. | A pointer list alone is not a proof. The paper's checker guarantee does not extend to a Bonsai implementation or establish sensor accuracy. |
| [FineMOP](https://gkevin.com/pdf/JiangETALICSE26.pdf) studies finer selection of affected specifications across Java revisions. | On change, invalidate verdicts reachable from changed rules, sensors, tool versions or worker membership. Fall back to full observation and replay if coverage cannot be bounded. | Java instrumentation savings do not establish safe event skipping in a dynamic agent system. Missing past events cannot be repaired by replay alone. |
| Worker membership and isolation | Key evidence by worker, generation and lease. Preserve old ownership intervals. A later worker cannot satisfy an earlier worker's scoped obligation by reusing a name. | The [dynamic topology pointer](https://doi.org/10.1016/j.jlamp.2020.100618) was inaccessible. This is a proposed negative control. |

## Proposed fixture · E30/E31

Define one rule for a sealed attempt. A publish event must have a preceding verified receipt for the same subject revision, task generation and lease. In a test-only trace compare full ordered replay with incremental state and independent witness replay at every prefix.

1. Open the attempt. Without a receipt or publication the obligation is pending. A receipt for the old lease followed by publication on the new lease is a violation once the preceding interval is complete.
2. Deliver the correct earlier receipt late. Before the gap is resolved report incomplete observation. Once order and coverage are confirmed, that publication satisfies the scoped rule. A receipt whose event time follows publication cannot repair a proven violation.
3. Duplicate the receipt, tamper with its subject, reuse a worker ID and change the monitor version. Verify stable duplicate handling, rejection of the altered witness and conservative rechecking. Seal the stream with a missing instrument and require unknown where the missing data can affect the verdict.

Compare with the same full evaluator and an independent table of expected verdicts to avoid shared bugs. Reject any unsupported pass, mismatch, stale reuse or accepted tampered witness. Then compare peak pending state, bytes per witness, update and check latency, unknown duration and replay frequency. If a small stream costs less to replay in full, prefer full replay. This refines the observation and trust questions in #56 and #57.

## Research handoff

researchStatus: experimentRequired

stopReason: The scoped comparison is specified. Its value and failure rate require local evidence. The external read cap was reached and the follow-up round was used.

budgetUsed: Owner scout, 4,000 estimated research tokens allowed for this investigation. Actual tokens and ceiling status unknown. External reads 4/4 including unsuccessful attempts, follow-up rounds 1/1. Prior discovery usage separately recorded in the issue.

remainingWork: Define source ordering, closure and observation coverage. Check scoped verdicts and witness rejection before optimizing replay.

experimentProposals: [Experiment E30/E31](../../docs/experiments/backlog.md#e30e31--research-lead-168) — proposed and unrun. Local execution requires separate authorization and a pinned baseline.

followUpLeads: None.

allocationRequests: None.
