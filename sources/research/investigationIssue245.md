# #245 · Change the starting state without changing the user’s request | Task261231024500

Decision: For tasks whose target is defined by starting data, test one matched pair before admitting the task to a benchmark. Keep the wording, permissions and grader fixed; change which concrete object satisfies the wording. If the verdict follows the old object rather than the requirement, quarantine the fixture. This tests task construction, not agent ability. Distinct from #63’s coverage of grader obligations, #212’s sampling across tasks and #237’s replay of validation commands on different code revisions.

Evidence and transfer:
- [Ning et al., AgentProofBench, §§3–4](https://arxiv.org/html/2610.34634v1): fixed instructions and acceptance programs, varied initial business data, independently labeled terminal outcomes. Error-free deployment panels accompanied correct delivery on both saved openings in 32/33 program assignments, versus 1/11 with panel errors. This is an association in Web tasks, not a causal improvement or estimate for Bonsai. Neutral continuation outperformed the tested generic verifier feedback: evidence for auditing a fixture, not adding a runtime gate.
- [Li et al., Long-Horizon-Terminal-Bench 2.0, primary abstract](https://arxiv.org/abs/2610.14146): a working artifact supplies parameterized public and held-out behavioral scenarios. This supports building from executable state, but does not show that an artifact’s historical behavior equals what a user wanted, or that only evidence available at request time was used.
- Integration boundary: benchmark authoring only. Keep the original request and independently identify the rule that defines the target from the permitted opening state. Exclude tasks with ambiguous targets, post-request information necessary to disambiguate, or inherently fixed target IDs. Two initial states test one binding, not general repository equivalence.

Scout-method disposition: matched-opening verifier state binding is directly supported; scenario construction from executable state is partially supported. Timestamp-restricted historical reconstruction, production session curation, multistep-flow calibration, behavior-preserving repo variants, executable preservation proofs, bug-preserving witnesses, reliability across equivalent repos and automatic targeted variants retaining a verifier are not independently established here. The added pointer arXiv:2610.14477 was requested but did not supply usable evidence for this decision. No recommendation to ship those methods.

Smallest E29 fixture (proposed, unrun): “Enable verbose logging for the active profile only.” Two synthetic config snapshots swap the active profile, A or B. For each, prepare an independently labeled terminal state editing the active profile and one editing the inactive profile: four verdicts. Compare a single-opening admission check vs the paired check on (i) a gold grader that reads activeProfile and (ii) a deliberately stale grader that always expects A. Accept the diagnostic only if it retains (i) without a false rejection, rejects (ii) that passed the single-opening check, and the unchanged wording uniquely specifies both outcomes. No model runs needed. Failure to distinguish them, or changed semantics beyond the intended binding, blocks this fixture. No trial, spend, implementation or adoption.

Usefulness: 5/10. One low-cost guard against a concrete benchmark construction error; narrow applicability and no measured Bonsai impact.

researchStatus: experimentRequired
stopReason: Matched-opening evidence supports one incremental benchmark decision; transfer requires a local fixture rather than additional reading.
budgetUsed: 4/4 external retrieval requests including repeats and unsuccessful reads (two initial abstracts; one follow-up round requesting full text for 2610.34634 and the 2610.14477 abstract); 1/1 follow-up round; estimated token ceiling 4,000, actual unknown. Internal repo reads separate.
remainingWork: Check one deterministic state-dependent benchmark fixture if separately authorized.
experimentProposals: E29 matched-starting-state fixture, proposed and unrun.
followUpLeads: None.
allocationRequests: None.
