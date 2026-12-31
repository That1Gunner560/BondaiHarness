# #274: Coalesce duplicate notifications, not changes to the evidence
Task261231030530. External methods review only. No deployment, new communication authority or trial.

**Decision.** Keep delivery volume and evidence coverage separate: an optional repeat notification may be coalesced only when the same authorized recipient, affected dependency, evidence revision and requested response remain unchanged. A new evidence revision with the same subject line must remain visible. A summary is not a receipt that a worker saw or acted on the change. This is a proposed host-side rule, not a finding about Bonsai's current delivery reliability. Unlike #75 (transport timing) and #76 (topology), the counterfactual here is whether a particular *revision* disappears under deduplication.

| Mechanism | Evidence and limits | Minimal decision test, not run |
|---|---|---|
| Repeated alerts | [Ancker et al.](https://link.springer.com/article/10.1186/s12911-017-0430-8): a retrospective study of 112 clinicians associated more repeated reminders with lower acceptance. Not a randomized suppression trial, and not evidence that unchanged information can safely be dropped in a coding harness. | Compare all notifications, subject-only suppression, and revision-sensitive coalescing on equal input; require no missed material updates relative to all-notifications. |
| Passive async awareness | [AgentRadio v1](https://arxiv.org/abs/2607.28430) describes a background mention listener while agents work. Four agents plus a phased protocol improved over one on repository Q&A; this does not isolate the listener's contribution or establish performance on edits. | Hold team, source messages and protocol fixed; compare phase-boundary reads with optional passive receipts. Count pre-decision uptake, not delivery alone. |
| Private vs group facilitation | [Córdova et al. v1](https://arxiv.org/abs/2611.19652): in 138 human groups solving a hidden-profile task, group-directed facilitation increased disclosure of correct-candidate information; individual messages reduced repetition of public information. No result establishes optimal routing for coding agents. | Within authorized audiences only, hold content fixed and measure omission and repetition separately by routing arm. No otherwise-private material enters a group. |
| Live vs hindsight intervention timing | Timing pointer requested but its substantive result was not established within this review; no empirical recommendation. | Freeze the decision window prospectively. Compare usefulness before action to hindsight labels for the same content; do not infer live success from hindsight. |
| Event-owner callback dispatch | Seed unreviewed; no endorsement of a callback system or inferred authority. | On synthetic read-only events compare broadcast with delivery to declared owner; mismatched or expired ownership must not grant action permission. |
| Event-response contracts | Seed unreviewed. Receipt, acceptance and action must not be conflated in evaluation. | Compare free-text acknowledgement with a typed receipt referring to event and revision; reject wrong revision. |
| Shared dashboards vs serialized revision | Seed unreviewed; no claim that dashboards stabilize or destabilize work. | Compare aggregate versus ordered revision visibility with identical update traces; record conflicting decisions and delay separately. |

**Bounded E06 refinement.** Replay a fixed series with exact repeats, changed evidence under unchanged labels, out-of-order repeats, changed recipients, and a mandatory stop. Track optional interruptions per recipient, correct latest-revision uptake before the dependent decision, stale action, and cost. Keep mandatory stops and original evidence independently available in every arm. Reject suppression if any material update or mandatory stop is lost; only compare reduced interruption when coverage holds. G0 can specify a trace; timely delivery and uptake need an observable backend. Neither transferability nor improvement measured.

researchStatus: experimentRequired
stopReason: Concrete revision-sensitive coalescing comparator identified; broader unverified methods explicitly deferred.
budgetUsed: Four external retrieval targets in one initial batch, zero repeats or follow-up rounds; three substantive sources verified, timing source not relied on. Internal issue and adjacent #75/#76 reports checked. Estimated token ceiling 4,000; actual unknown.
remainingWork: Separately authorized matched replay, operational definition of material change, and reliable pre-decision observation.
experimentProposals: E06 all-alert vs subject-only vs revision-sensitive dedup fixture; proposed/unrun.
followUpLeads: None requested.
allocationRequests: None.
