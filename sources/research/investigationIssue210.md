# #210 | Interrupt recovery itself, then test whether the fix still works

Task261231022605. Usefulness: **5/10**, a practical addition to an existing test, not a measured reliability gain.

**Decision.** Extend a proposed bounded fake-receiver test with a second interruption *during the repair*. Score trustworthy recovery, safe unresolved holds, and false completion separately. A one-fault success rate can conceal a repair step that cannot itself resume. This changes test selection, not Bonsai's production retry policy.

| Method and primary evidence | Assumptions, integration boundary, and falsifiable check |
|---|---|
| Recursive recovery checking: [FiSC, Yang et al., OSDI 2004](https://www.usenix.org/legacy/event/osdi04/tech/yang/yang_html/index.html) captured recovery-tool writes and checked recovery from interruptions during those writes. | Transfer the second interruption, not the filesystem model. An independently observable receiver plus durable local state are needed. Interrupt the local receipt update during reconciliation, restart, then compare the reported outcome with the receiver ledger. FiSC's filesystem findings do not establish Bonsai incidence. |
| Outcome-guided selection: [Alvaro et al., SIGMOD 2015](https://people.ucsc.edu/~palvaro/molly.pdf) selected faults by tracing what supported a known successful outcome. | Use a successful recorded reconciliation to identify an actually exercised boundary rather than generating arbitrary pairs. Incomplete lineage and nondeterministic agent calls invalidate any coverage guarantee. Retain ordinary single-fault fixtures as a control. |
| Matched intervention: [Mazumder & Lia, AgentCheck, preprint abstract](https://arxiv.org/abs/2607.11098) compares mitigation on/off against an identical perturbed tool response; retries helped timeout cases but not stale-data cases in the reported comparison. | Freeze initial receiver state and injected fault, and use deterministic fixture responses after divergence rather than live writes. Score each fault class separately; a timeout improvement is not evidence for stale evidence. |

**Delta and countercase.** #6/#192 cover detecting stalled progress; #85/#205 cover ambiguity and retry scope; #191 already covers deterministic crash/concurrency cuts, authoritative effects, and receipts. Do not propose any of those anew. The independent decision here is to include cuts conditioned on successful entry into recovery, paired across policies, and test whether the *second* cut reveals anything the single-cut suite missed. If existing fixtures already enumerate that exact two-stage schedule and assert the same oracle, reuse them and add no case. No general-purpose model checker or provider-side change is warranted. The other five scout pointers were not verified; routine fallback exercise, orthogonal fault matrices, competence benchmarks, simulator fidelity and teammate-response perturbations carry no independent evidence claim here.

**Proposed comparator, not run.** Within E04/E30, take one synthetic operation with a durable receiver effect but lost acknowledgment. Compare (A) first fault only to (B) the same first fault plus interruption between reading authoritative effect and saving its receipt; compare current and candidate recovery against identical fixtures if a candidate exists. Include a no-fault baseline and an unavailable-receiver control. Verify exactly one effect, no unsupported success, and after restart either a correct completion when evidence returns or an explicit hold within the existing deadline. Report paired newly caught invariant failures and whether a fixed case regresses the clean or single-cut controls. No unique failure or oracle coverage beyond the existing suite means no demonstrated incremental benefit.

- researchStatus: experimentRequired (scoped external investigation complete)
- stopReason: Independent test-selection decision supported; effects require a local comparator.
- budgetUsed: 3 external source retrievals, 0 follow-up rounds; 4,000 estimated-token allocation, actual token use unknown. Internal issue lookup separate.
- remainingWork: None for the literature decision. Local impact unmeasured.
- experimentProposals: Optional nested recovery-interruption comparator in E04/E30, unrun and not adopted.
- followUpLeads: None.
- allocationRequests: None.
