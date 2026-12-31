# Check whether a recorded run can support a different decision

[High-priority lead #172](https://github.com/That1Gunner560/BondaiHarness/issues/172) · 2026-12-31 · Task261231190240 · Owner scout · Base `d87279225f213a41f5cc9fc264715168f75f7d13`

**Recommendation.** Start with a replay that executes one changed host component and verifies the resulting state. Reserve live branching for checkpoints that pass restoration checks. Once an action changes the environment, replaying later observations from the original run can give the changed agent information it could never have obtained.

## Evidence and limitations

[The Replay Gap](https://arxiv.org/abs/2608.08239) compares model swaps with same-model control forks and reports substantial divergence after changing the model. It also finds control noise can depend on the serving configuration. [Chronicle](https://arxiv.org/abs/2609.20625) describes running selected components against recorded boundaries. Its reported incident set is small and uses simulated model boundaries. [Glasserman and Yao](https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf) discuss synchronization and conditions for variance reduction with common random numbers. These results do not establish deterministic hosted inference or a universal replay speedup. The [additional replay pointer](https://arxiv.org/abs/2611.06924) was inaccessible.

## Four questions a replay can answer

| Capability | Minimum evidence | Limit |
| --- | --- | --- |
| Projection | Compute an alternative summary from the same immutable observations. | Supports different accounting or views of the same history only. |
| Regression replay | Feed compatible recorded inputs into the actual changed code, then independently check its branch, outputs and state changes. | A stubbed component cannot demonstrate its own repair. A mismatched request invalidates a recorded answer. |
| Counterfactual branch | Restore a verified checkpoint, change one decision, and regenerate every affected downstream observation in isolation. | An old suffix loses validity after a consequential divergence. A new observation must come from the fork or remain unknown. |
| Operational resume | Verify durable state, outstanding tool receipts, current authority, available provider state and live external effects. | An isolated reproduction cannot by itself authorize resumption or repetition of an effect. |

## Discriminating fixture · E30/E04

A recorded tool reports success but leaves a configuration file unchanged. In the candidate branch a repaired wrapper actually writes the file. A stub of the old write will conceal the repair. Reuse the pre-call model request only while its inputs match, execute the wrapper in a disposable copy and independently inspect file contents, sibling fields and the effect count. Recompute the following read and tests. Identical console output or a passing unrelated test cannot settle this comparison.

| Proposed control | Compare with | Decision or failure signal |
| --- | --- | --- |
| Checkpoint qualification | Compare a restored copy with the original pre-intervention state. Include workspace, pending operations, session and tool revisions, scheduling batches, environment and test invocation. | Record a specific unsupported boundary if a pending effect, dependency or required provider state cannot be reconciled. Retain failures in the recovery denominator. |
| Test ordering | Record requested selectors and the resolved order, seeds, sharding and runner settings. Reverse one order-sensitive pair. | A set-only trace must fail the fidelity check when the order changes behavior. |
| Randomness | For controllable simulation inputs, pair by task, logical event and draw role. Insert an extra retry in one arm. | Unrelated events must retain their assigned draws. New events get new draws. Treat unseedable model calls as stochastic and estimate variability with replicated controls. |
| Failure ranking | Rank candidate points by first observed invariant breach and affected dependencies. Compare with uniform eligible checkpoints and a fixed last-failure rule. | Measure verified rescues per replay budget on held-out incidents. A ranked suspect is a hypothesis. |
| Recoverability | At several preselected cuts run a no-change continuation and a one-change fork with the same remaining budget. Include an unchanged restoration control. | Compare restoration fidelity, paired task success, lost prior behavior and intervention cost. A spontaneous recovery weakens a necessity claim. One rescue cannot prove the change was essential. |

Extend #56, #87 and #163. Prefer offline boundary tests when they answer the question. For live comparisons report unsuccessful restores, first divergence, independent effect mismatch, final verified behavior, latency and calls. On an opaque route, state which portions were replayed, re-executed or unobservable. Never turn a projected score into a claim of recovered behavior.

## Research handoff

researchStatus: experimentRequired

stopReason: The external evidence supports the scoped comparison. Applicability and effect size require local verification. The external read cap was reached. The single follow-up round was used.

budgetUsed: Owner scout, 4,000 estimated research tokens allowed. Actual usage and token ceiling status unknown. External reads 4/4 including repeats and failed access, follow-up rounds 1/1. Prior discovery usage recorded separately in the lead.

remainingWork: Identify which boundaries can be restored and measured independently. Establish the unchanged replay noise floor before interpreting any intervention.

experimentProposals: [Experiment E30/E04](../../docs/experiments/backlog.md#e30e04--research-lead-172) — proposed and unrun. Requires a pinned baseline and separate authorization.

followUpLeads: None.

allocationRequests: None.
