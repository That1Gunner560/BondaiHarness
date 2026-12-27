# E04 methods — distinguish a reasoning stall from a difficult task

**Status:** Methods recommendation only; archival review pending, local
experiment required. No product change, restart policy adoption, trial,
allocation or experiment-status change is included.

**Source of this note:** the already-posted
[preliminary read-only methods observation on issue #6](https://github.com/That1Gunner560/BondaiHarness/issues/6#issuecomment-8111150865),
under the separate
[follow-up claim](https://github.com/That1Gunner560/BondaiHarness/tree/Task261226200021)
and its [issue receipt](https://github.com/That1Gunner560/BondaiHarness/issues/6#issuecomment-8111379095).
This note archives the existing source triage and synthetic example. No
additional literature retrieval occurred in this archive step. Existing scout
Task768556642392, E04's backlog row and all previous notes remain unchanged.

**Pinned context:** [main 3d85dbc0](https://github.com/That1Gunner560/BondaiHarness/tree/3d85dbc0aa30594290750a8e1102e6551848ec05),
[existing E04 comparison](https://github.com/That1Gunner560/BondaiHarness/blob/3d85dbc0aa30594290750a8e1102e6551848ec05/docs/experiments/backlog.md#e04--recovery-after-a-stall--method-question-6),
[trial template](https://github.com/That1Gunner560/BondaiHarness/blob/3d85dbc0aa30594290750a8e1102e6551848ec05/docs/experiments/trialTemplate.md).
Relevant recorded rules: D006, D243359284510N02–N03. Q001 remains open:
the comparable G1 revision and independent evaluation conditions must be
established before local performance claims.

## Decision and concrete proposed correction

The question is whether E04's controls can distinguish an intervention that
helps a particular stalled attempt from a policy that merely redistributes
work across easy and hard issues. The existing plan is strong: continuation,
one cause-separating diagnostic and fresh-worker recovery at a matched repeated
failure plus random intervention. The proposed clarification is to match the
frequency of the **same intervention within each issue and prospectively
eligible checkpoint/remaining-budget stratum**, not merely across the pooled
corpus. Pre-register the trigger and eligible risk set before viewing the
outcome. Compare against uninterrupted continuation as well as the
within-stratum matched random control.

### Why the distinction matters

Illustration using hypothetical probabilities only. Suppose half of issues
are easy and half hard, with no informative within-issue attempt signal.

| Issue class | Continue success | Cold restart success on residual budget |
|---|---:|---:|
| Easy | 0.8 | 0.2 |
| Hard | 0.2 | 0.1 |

A random policy restarts half the attempts in each class and obtains
\(0.5(0.5\times0.8+0.5\times0.2)+0.5(0.5\times0.2+0.5\times0.1)=0.325\).
A policy which restarts all hard issues instead obtains
\(0.5\times0.8+0.5\times0.1=0.45\).
The apparent gain of 0.125 against pooled random is entirely issue selection.
Always continuing gives \(0.5\times0.8+0.5\times0.2=0.50\),
higher than both policies. This is not measured Bonsai data.

## Previously reviewed primary sources

- [Srinivasan et al., Continue or Restart?, arXiv:2610.35971v1, §§III-F,
  IV-D Tables IV–VI, V and VI](https://arxiv.org/html/2610.35971v1).
  Early within-task ranking was near chance on the studied coding traces.
  At the shared 75k transcript-token cap, continuation outperformed all 56
  tested cold-restart configurations on both reported resolution and token
  cost; the comparison across all caps favored continuation in 216 of 224
  configurations. Their exact decomposition attributed an apparent
  learned-versus-random differential chiefly to between-issue allocation.
  This is retrospective replay in particular model/framework settings and not
  a conclusion about late state-preserving intervention or live timing.

- [Zheng et al., Long-Horizon Scaling: Stalls Predict When, Headroom Predicts
  How Much, arXiv:2609.35236v2, §§6 and 9](https://arxiv.org/html/2609.35236v2).
  In the revised December study, restarting after a dry spell was not better
  than tuned baselines at equal realized agent time. The more promising
  controller used historical reference scores to estimate further potential.
  Replay did not charge verifier or restart setup time. Gen 1 should not
  infer such reference scores for unfamiliar tasks; a dry spell alone is not
  grounds for interrupting a healthy worker.

- [Jain and Vedam, Monitor Accuracy Isn't the Answer,
  arXiv:2610.36544v1, §§4, 6 and 7](https://arxiv.org/html/2610.36544v1).
  Evaluate a detector through the value of the ensuing action, not its
  classification accuracy alone. Their study of 194 executions on 19 selected
  SymPy issues did not positively replicate the earlier apparent restart gain
  in prospective cohorts; none of 103 live-data audit comparisons met the
  paper's specified confidence criterion. This is a useful control against
  optimistic generalization, not a proof that all recovery mechanisms fail.

- [Zhuang et al., AgentRewind, arXiv:2608.14380v1, Table 4 and Appendices
  B.4/C.5](https://arxiv.org/html/2608.14380v1).
  Fifty paired copies of repeatedly failed endpoints had 8% recovery under
  continuation and 30% under aligned rewind, with both arms receiving the
  same recovery prompt. The comparison did not impose equal finite step,
  wall-clock or rewind limits. Its controlled workspace snapshot does not
  reverse external service or process effects. This supports testing
  checkpoint-preserving recovery as a separate action, not importing its
  effect size or granting recovery permission.

## Proposed smallest local comparison, not authorized here

- Separate deterministic dead-worker/scheduler health recovery from healthy
  worker reasoning stalls. A provider, policy or approval hold, unresolved
  external effect or unverified process containment is not an eligible
  intervention opportunity; preserve its hold and continue only independent
  authorized work.
- In a future authorized trial, use identical starting state, permitted
  materialized revision, model, tools, instructions, tests, cache conditions
  and remaining budget. Freeze the trigger and eligible checkpoint window
  before outcomes. Include all eligible healthy-worker attempts, not only ones
  flagged as stalled.
- A possible small pilot: six held-out issues with four independently generated
  eligible prefixes each, 24 paired endpoints. Compare uninterrupted
  continuation and one bounded cause-separating diagnostic followed by
  continuation. A fresh worker with preserved verified state is a separately
  budgeted third arm only if initial results justify it. These counts are
  provisional experiment design, not an actual allocation or run.
- Derive an equally frequent, identical-action random intervention comparator
  within issue/checkpoint/budget strata from paired outcomes. If a stratum lacks
  both flagged and non-flagged eligible cases, abstain or mark the comparison
  inconclusive rather than pooling across different issue difficulty. If using
  repeated intervention decisions instead of the pre-registered single
  checkpoint, compare complete policies on separate matched runs so earlier
  actions cannot confound later eligibility.
- Charge all setup, verification, coordination, waiting, recovery and follow-up
  costs. Report whole model requests including retries, measured actual
  elapsed time and actual usage classes if observable; unknown measures stay
  unknown. Account for interrupted attempts that would have succeeded,
  censored/failed runs, retained behavior on independently evaluated final and
  follow-up revisions, time to first independently verified meaningful action,
  and human rescue effort.
- Stop on a protected-behavior or authorization violation, ambiguous external
  effect, unavailable baseline, unusable measurement, or predeclared resource
  cap. Do not choose the trigger on evaluation outcomes. An apparent advantage
  that disappears against within-stratum random or uninterrupted continuation,
  any protected regression, or inconclusive uncertainty does not justify
  automated intervention. Final product and adoption decisions need normal
  independent owner review.

The prior methods triage identified a concrete control amendment. It did not
establish any local performance improvement. Preserve E04 as proposed/unrun
and keep its official record and the scout's claim untouched.

```text
researchStatus: experimentRequired
stopReason: concrete control correction identified; efficacy requires local E04 comparison rather than further literature; this step archives prior observations only.
budgetUsed: prior read-only contributor triage, not formal deep allocation; four distinct primary papers inspected, exact cumulative source/round/token counters and token-limit status unknown; no new source retrieval, no claim of cumulative budget compliance.
remainingWork: independent owner review of this methods note; Q001 baseline and separately authorized, resource-capped E04 comparison with independent evaluation.
experimentProposals: refine existing E04 control; proposed/unrun, no new experiment ID or backlog status change.
followUpLeads: none.
allocationRequests: none; remaining question needs local comparative evidence.
```
