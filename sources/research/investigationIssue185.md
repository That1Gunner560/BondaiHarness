# Separate where work is split from how much context survives

[High-priority lead #185](https://github.com/That1Gunner560/BondaiHarness/issues/185) · 2026-12-31 · Task261231194316 · Owner scout · Base `42edb41bb54b3b60f26ef313c35b8f56884bf6d5`

**First comparison.** Keep the same executor, tools, roles, initial state and total allowance. Test one uninterrupted run against a small number of balanced, contiguous segments. Then hold the boundaries fixed and vary the compactor. This isolates two decisions a combined benchmark would obscure.

[Trace-GRAF](https://aclanthology.org/2026.emnlp-industry.265/) uses ordering violations and unrelated drift in a single-agent trace to estimate useful granularity in strictly sequential workflows. Its boundary comparison found no significant success advantage for semantic segmentation in that setting. More segments rescued some cases and regressed others. [CompAct-Bench](https://arxiv.org/abs/2611.25673) inserts controlled boundaries into successful trajectories, matches retention and evaluates downstream completion. It identifies incorrect state reconstruction as well as omission. Neither result supplies a universal threshold for Bonsai.

## Proposed comparison · E05/E28

| Intervention | Control and assumptions | Deciding observation |
| --- | --- | --- |
| Number of segments | Compare no split, a fixed small split and a rule based on observable ordering failures or unrelated actions. Keep each mandatory handoff intact. | Gains over the fixed split must survive handoff and diagnostic costs. Count regressions among previously successful runs. |
| Boundary placement | At equal segment count and comparable token loads compare contiguous cuts with dependency-aware cuts at eligible checkpoints. | Verify state continuity, duplicated calls and missed dependencies. Do not cut through an unresolved effect unless it has a restorable receipt. |
| Compactor choice | At the same cut, fork a full-history control where feasible and compacted continuations using the same executor. Match realized retention bands, not requested summary size alone. | Score the next admissible action, completion, inherited tests, repeated reads and protection of pending work. Charge compaction and any tuning retries. |

**Concrete fault.** The agent has edited a parser and run a unit test. A required integration check is still pending. Insert a boundary immediately before the integration check. A summary saying “testing complete” is a state error even if every file name is retained. Compare that with a summary omitting the unit-test result, which may cause redundant work. Include a legitimate out-of-order pair of independent checks to catch false ordering alarms.

For each cut report retained pre-cut context divided by original pre-cut context under the same counting convention. Report mandatory overhead and total next-request size separately. If rendered input is hidden, label the ratio a host estimate. When the full-history arm cannot fit, move to a common earlier checkpoint or mark that comparison unavailable.

A successful-only panel measures preservation. Use a second representative panel including failures for net benefit. Derive a live selector from prior observations only. A label obtained by finishing the baseline may be used in retrospective analysis, but relying on it at dispatch would require running and charging that baseline. On partial-order work, align against legal prefixes as in #181. Prefer fixed boundaries unless the adaptive rule adds value on unseen families. This builds on #167 and #172.

## Research handoff

researchStatus: experimentRequired

stopReason: The scoped comparison is specified. Transfer to Bonsai requires local evidence.

budgetUsed: Owner scout, 4,000 estimated research tokens allowed. Actual tokens and ceiling status unknown. External reads 2/4 including repeats and failed attempts, follow-up rounds 0/1. Earlier discovery usage recorded separately in the issue.

remainingWork: Specify observable workflow prerequisites and retention units. Calibrate only on development traces and verify segmentation and compaction effects separately.

experimentProposals: [Experiment E05/E28](../../docs/experiments/backlog.md#e05e28--research-lead-185) — proposed and unrun. A pinned baseline and separate authorization are required.

followUpLeads: None.

allocationRequests: None.
