# #129: Separate trigger coverage, grader drift and held-out harness gains
Task261231041213 · owner-side methods review; no trial or adoption.

**Decision:** A candidate’s score rising under a new evaluator is not enough to credit the harness. Cross old/new traces with old/new evaluators. A grader can change outcomes on identical behavior, while an optimization that never fires has not been exercised. Use trigger-directed cases for correctness, not to estimate how often the optimization helps. In contrast, #63 audits evaluator obligations; #87 uses cut-point replay to test a repair. Neither comparison alone measures how much of a release delta came from the harness versus its grader.

**Methods, comparators and disposition.** “Proposal” below means an unverified scout pointer, not a source-backed result.

| Method | Minimal comparator and evidence needed |
|---|---|
| Targeted repair vs transfer (proposal, 2610.14662) | Compare old/new harness separately on targeted failures, matched nontargets and untouched tasks. Claim repair only for the target; claim transfer only for independently verified held-out improvement without a protected regression. |
| Force activation | [Optimuzz (PLDI)](https://doi.org/10.1145/3729275) targets an optimization and checks correctness of transformed programs. For Bonsai, compare feature off/on on eligible fixtures, require a recorded activation and unchanged protected obligations, and add an ineligible fixture. This tests the executed path, not prevalence or model equivalence. |
| Compliance before best-of selection (proposal, 2609.33812) | At identical attempt budgets compare score-first vs compliance-first selection. Accept only compliant results, counting all-invalid batches as failures. Report per-attempt alongside selected outcomes. |
| Rescore identical executions | [TRACE](https://arxiv.org/abs/2610.11678) shows identical operations can change verdict after a tool rename and identical reruns can fluctuate. Score frozen artifacts and trajectories from both harnesses with both graders; retain disagreements rather than pooling them. A grader-only gain is not evidence of harness improvement. |
| Editable intervention map (proposal, 2612.06334) | Compare narrower vs existing authorized scope with fixed budget; require a diff confined to the declared surface and independent behavior checks. Do not expand permissions to test this. |
| Implementation-independent rubric (proposal, 2612.33053) | Derive observable obligations and boundary cases from a failure; compare two different conforming implementations and a deliberately failing fixture. Reject a rubric that singles out a particular implementation. |
| Independent multi-claim audit | [Audited Discovery](https://arxiv.org/abs/2612.23740) separates exploration from testing registered claims on withheld data with false-discovery control. Register the entire candidate family before audit; compare with selecting winners on exploration data. Correction can sacrifice true findings; an undersized or reused holdout cannot certify a release. |
| Same-start optimizer generations (proposal, 2612.14010) | Reset each optimizer generation to the same initial harness, tasks and budget; compare independently verified gains across starts. A better descendant alone cannot show the optimizer improved. Not needed for a single static change. |

**Bounded unrun comparator:** Pick one context-selection change. In G0, freeze identical task inputs and compare baseline/candidate context packets for activation, required references and token cost; do not infer downstream task success. For G1, if matched execution is available, freeze model/version, task-family split, tool permissions and budget. Run both harnesses in randomized order with repeats on discovery and untouched task families. Capture immutable output/trace snapshots, independent executable task checks, elapsed time and tokens; rescore snapshots under both graders without rerunning the agent. Report paired outcomes by task, not by individual tool call. Use a renamed-but-semantically-identical log as grader-only control. Predeclare practical improvement and cost tolerance; withhold promotion on ambiguous effects or insufficient independent tasks. Do not infer that grader and harness effects add: report any interaction. None of these tests requires a new provider permission; missing hooks constrain the claims.

researchStatus: experimentRequired
stopReason: Bounded source review identified a distinct acceptance decision; Bonsai effects require an independent comparison.
budgetUsed: Four external document requests counting the repeat within one follow-up round; three primary abstracts inspected. Estimated-token ceiling 4,000; actual usage unknown.
remainingWork: Collect compatible snapshots and independent holdouts only if a trial is authorized. Five other scout methods remain unverified; the separate compiler preprint pointer was not read.
experimentProposals: One bounded paired context-selection comparison separating activation, grading changes and held-out task performance; proposed, not run.
followUpLeads: None queued.
allocationRequests: None.
