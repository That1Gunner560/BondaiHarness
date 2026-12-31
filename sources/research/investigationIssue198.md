# #198 | Measure what a successor must rediscover
Task261231021420; [normal lead](https://github.com/That1Gunner560/BondaiHarness/issues/198). Research recommendation, not a runtime change. Prior [#77 report](https://github.com/That1Gunner560/BondaiHarness/blob/main/sources/research/investigationIssue77.md) concerns evidence visibility across active workers. This decision instead concerns transfer to a fresh owner at a frozen revision.

**Decision:** For unavoidable takeovers, test a short, revision-bound evidence note against repository-only resumption before standardizing its format. Do not create a handoff just to gain efficiency. The successor must validate artifacts, not trust a predecessor’s confidence.

**Evidence:** KC & Budathoki’s [published study](https://aclanthology.org/2026.emnlp-main.738.pdf), pp. 17110–11, freezes SWE-bench Verified work after a first edit, validation result or post-failure edit. Three successor models, 75 source tasks, 181 checkpoints: adding predecessor context rather than only a checkout reduced median events by 20–59% and cumulative prompt tokens by 42–63% in their setting. Solved-rate effects were smaller and model-dependent. Raw traces, summaries and fixed-field notes are different alternatives; the pooled ranges do not establish one optimal schema or the net benefit after recording costs. The [arXiv version](https://arxiv.org/abs/2606.02875) and [ACL landing page](https://aclanthology.org/2026.emnlp-main.738/) describe the same work, not independent replications. In [Chen et al.’s preregistered handoff studies](https://arxiv.org/abs/2612.04274), the abstract reports no consistent interface advantage across original and fresh task families; single-context execution was cheapest on those decomposed constraint tasks. Not a contradiction: elective parallelism differs from mandatory interrupted coding takeover.

| Candidate | Runtime contract / status |
|---|---|
| Preserve evidence | On reassignment, pass checkpoint ID, changed artifacts, observed test result, unresolved question and next verification. Mark hypotheses separately; only authorized artifacts visible to successor. Supported comparison; exact fields are a local hypothesis. |
| Measure rediscovery | Count repeated already-settled investigations separately from justified revalidation after a revision change. Compare total acquisition, production and use costs rather than successor-only tokens. Supported evaluation direction. |
| Fresh task families | Hold out a different repository/task family; reject format-wide conclusions from a win on the tuning family. Supported as evaluation discipline, not a Bonsai gain. |
| Receiver confirmation | Optional acknowledgment of revision/critical constraint before a consequential edit, not signoff on correctness. Benefit unverified; avoid blanket extra turn. |
| Pre-interruption breadcrumb | Opportunistic next verification pointer on a planned pause; abrupt cancellation cannot depend on this callback. Individual effect unverified. |
| New-maintainer modification | Independently score a fresh successor’s patch against hidden behavioral checks, not recall of the note. Useful proposed endpoint; separate cited maintainer method unverified. |
| Ownership timing | Record whether evidence was coherent or investigation unresolved; do not block necessary reassignment or mandate waiting. No verified optimal handoff point. |
| Self-inspection before interruption | Bounded lookup of permitted versioned artifacts before asking the specialist; request help on absent/stale evidence. Separate productivity effect unverified. |

**Unrun E06 companion comparison** (not a redefinition of the existing parallelism experiment): use the same interrupted checkout and fresh successor with identical access/task, comparing repository-only versus repository plus bounded evidence note. Include a single uninterrupted owner as a separate cost reference for elective transfers, not the paired takeover baseline. Hold model, budget and acceptance tests fixed. Fixture: note marks validation green for an older revision; current change violates a cross-file constraint. Successor must detect stale evidence and pass the actual current regression check. Measure solve/test pass, missed stale facts, repeat settled investigations, end-to-end tokens including note production and fallback, and time to verified completion; abstain if backend hides tokens rather than infer usage from event count. Promote only if the efficiency gain survives note cost and a held-out family without lower correctness or stale acceptance. Smaller or inconclusive pilot is not adoption evidence.

**Boundary:** Requires a fresh successor and accessible frozen checkout; direct text notes do not require model internals. Where commit/worktree cannot be pinned, comparison is invalid; if state cannot survive cancellation or successor lacks access, fall back to ordinary resumption/explicit verification, never expand privileges. G1 backend availability and effect sizes unmeasured.

- researchStatus: experimentRequired (bounded external investigation finished)
- stopReason: External decision resolved; further reading cannot estimate Bonsai’s net benefit.
- budgetUsed: 4 external retrieval requests: 3 initial URL opens, 1 follow-up PDF open (including duplicate publication views); one follow-up round; 4,000 estimated-token ceiling, actual token meter unavailable.
- remainingWork: Local transfer, capture costs and backend support untested; no local trial or change made.
- experimentProposals: Existing E06 companion comparator described above, unrun.
- followUpLeads: None; isolate optional mechanisms only if the paired trial warrants it.
- allocationRequests: None.
