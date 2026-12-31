# #263: A consumer can draft against a partial interface without accepting it

Task261231025820 · normal priority · bounded external investigation.

**Decision for trial:** Separate “this consumer can start reversible work against interface revision X” from “this dependency currently passes” and “the overall job is complete.” A producer’s readiness declaration is none of the latter two. Record the first passing step, the last checked revision, and any later failure separately. A later producer edit invalidates dependent evidence; unrelated consumers need not restart. This concerns individual edges before the final gate, not general handoff ownership, coherent assignment snapshots, or promoting a partially complete group.

- [AECP v2](https://arxiv.org/abs/2610.06481v2) places interface commitments in structured artifacts and has the harness detect deviations and notify affected agents of revisions. The authors report better benchmark outcomes than free-form communication across three coding suites. This bundled comparison does not isolate the benefit of forbidding chat. Try enforcing only consequential interface agreements; permit ordinary clarification. Costs include checker maintenance and noisy mismatches if contracts encode incidental details.
- [AsynCodeBench v1](https://arxiv.org/abs/2609.32662) provides executable checks on 52 directed dependencies across 19 tasks. Its final dependency pass rate and first resolution step distinguish eventual success from how soon a dependency became usable. They do not establish that a past pass is still valid or that an untested semantic dependency is satisfied. Only instrument edges with meaningful checkers; count uncheckable edges separately, not as passes.
- [Brinkmann & Wynn, Systems (2025), sections 3.2 and 6](https://www.mdpi.com/2079-8954/13/8/674) describe consumer-relative maturity, including completeness, precision, stability and fidelity, and a maturity grid assessed through practitioner feedback. This is human engineering evidence, not a validated classifier or scheduling policy for software agents. A consumer could draft a parser against a known field name while postponing behavior that depends on unresolved nullability. Prefer recording the missing assumption over requiring a full maturity grid for every artifact.

**Proposed comparison, not run:** On matched two-consumer fixtures, compare producer-complete gating with a fixed-contract draft gate; then add revision-bound checks/invalidation to isolate their effect. Cover a stable interface, a breaking nullability change after first pass, and an irrelevant producer edit. Keep branch isolation, final semantic checks, and acceptance criteria identical. Track time to first valid consumer result, final edge pass rate, stale accepts, unrelated restarts and rework/checker cost. A single stale publication or skipped required check fails the candidate irrespective of speed. A rank-ordering of maturity dimensions, accuracy of automated classification, and any Bonsai speedup remain unverified.

researchStatus: experimentRequired
stopReason: All three seed methods identified; the remaining decision depends on Bonsai-local evidence.
budgetUsed: 4 external retrievals (three distinct seed opens; one same-page follow-up on fidelity), one follow-up round; 4,000-token estimate, actual unknown. Internal repository read: issue #263.
remainingWork: If separately authorized, define semantic edge checkers and run matched fixtures; no local trials, adoption, or implementation performed.
experimentProposals: Proposed E comparator: revision-bound partial interface readiness versus producer-complete gating, with fixed-contract ablation.
followUpLeads: None.
allocationRequests: None.
