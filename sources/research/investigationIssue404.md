# #404: Prefetch documented specialist answers only during an observed availability gap
Task261231035658 | Parent-ready methods review; no implementation or adoption.

**Decision.** Do not use task difficulty, time zones, or a slow specialist reply as permission to bypass an expert. Test an explicit trigger: a dependent task needs a routine, documented answer; the specialist's actual queue or availability signal indicates a wait; and a read that the worker is already authorized to perform can finish before that wait ends. Skip if availability is unknown, the expert can respond immediately, or retrieval would compete with the blocked expert. A successful read permits reversible preparation, not acceptance of specialist-owned decisions.

**Primary evidence and limits.** [Jin et al., abstract](https://arxiv.org/abs/2612.32963) and [paper, sections 7.2–7.3](https://arxiv.org/pdf/2612.32963): observational records across 7,074 teams at one company associated voluntary AI adoption with larger release gains where junior and senior staff had wider time-zone gaps. The researchers could not observe actual waiting, questions, consultations, defects or review duration. The assistant was not an experimental prefetch scheduler. Documented recurring questions are a plausible target; fewer review requests are not evidence of adequate review. Human time-zone findings cannot predict hosted agent queue delays, local resource contention or Bonsai speedup.

**Delta over completed work.** [#67/E35](https://github.com/That1Gunner560/BondaiHarness/issues/67) already covers read-only speculation and break-even; [#77/E05/E28](https://github.com/That1Gunner560/BondaiHarness/issues/77) covers worker-scoped packets and mandatory shared information. Reuse these controls. The distinct variable is observed specialist availability with mandatory review held fixed, not a new retrieval stack.

**Minimal design.** For eligible questions, prepare an expiring, worker-scoped pointer to an authoritative artifact at a pinned version, accompanied by the unresolved question and outstanding review requirement. Reject a stale, conflicting or unauthorized source and queue the expert. Do not mark the review completed, launch a model call speculatively, or treat generated notes as authoritative. Prefer on-demand when there is no reliable availability signal. Hosted route: respect provider boundaries and use scheduler-owned queue observations; local route: include resource contention and invalidation. Neither needs cross-worker access expansion.

**Unrun comparison.** Replay matched dependency waits, including a no-gap stratum, on identical task snapshots. Compare on-demand only, difficulty-triggered prefetch, and observed-gap prefetch under the same capsule/token budget, model, access rights and mandatory reviewer. Measure time to *reviewed* completion, wasted reads/tokens, source staleness, expert corrections, and every missing mandatory review. Keep disabled unless the gap arm improves reviewed completion after retrieval and rework costs versus both controls; any skipped sign-off disqualifies it. No effect size or threshold inferred.

researchStatus: experimentRequired
stopReason: External review complete; incremental trigger isolated, direct Bonsai effect unsupported.
budgetUsed: 2 external retrievals including one follow-up; 4-request maximum, one follow-up allowed. 4,000 estimated-token ceiling; actual token count unknown. Internal issue and related dispositions checked separately.
remainingWork: Separately authorize and run the matched local replay, if eligible cases exist.
experimentProposals: Proposed, unrun availability-stratified E35 comparison with #77 packet and review policy fixed; no new experiment ID assigned.
followUpLeads: None.
allocationRequests: None.
