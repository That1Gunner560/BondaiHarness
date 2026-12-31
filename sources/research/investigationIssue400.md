# #400: Test the advice separately from the comment syntax
Task261231035424 · Normal priority · Research-only decision

**Decision.** Do not use comment density as a progress metric or ask every worker to add comments on the strength of this evidence. Test whether an available, task-specific hint helps a worker, and test separately whether wrapping that very same hint as a comment helps. Both can be tested through a G0 context packet or G1 worker message without changing source files. Such a test is an adaptation, not a reproduction of decoder prefilling.

**Evidence and applicability**

| Method | What the primary source establishes | Bonsai implication |
|---|---|---|
| Observe comment frequency/intent or ask a worker to comment | On LiveCodeBench neither frequency nor broad intent reliably predicted first-attempt test success. Prompt variants usually did not recover the gain from stronger-source comments. | A style instruction is not equivalent to supplying problem-specific advice. |
| Condition on a stronger model's generated comments | Pan et al. prefixed weaker recipients with comments taken from stronger models' solutions. Comments from passing solutions improved performance on average, while those from failed solutions did not reliably do so. | Interesting upper-bound diagnostic, not a deployable method of finding correct hints: a solution's eventual test result is unavailable at routing time, and passing tests do not certify each extracted comment. |
| Counterfactual comment blocks | The study compared source-correct, source-wrong, shuffled line order, wrong-topic and length-matched random-text blocks. Wrong-topic blocks lowered performance; an on-topic signal is not interchangeable with generic text. | Include a placebo. An irrelevant hint losing does not by itself show a relevant hint beats giving no guidance. Line shuffling does not isolate comment syntax. |

Primary source: [Pan et al., Talking to Itself While Coding](https://arxiv.org/abs/2609.09242), especially [§4.1, controlled interventions](https://arxiv.org/html/2609.09242v1). Benchmark code generation with stronger-to-weaker transfer is not repository editing across tools and checks. Models differ; no Bonsai effect size or backend-prefill capability is inferred.

**Proposed E11 comparison, not run.** Freeze task/revision, ordinary context, worker, turn budget, and hidden evaluator. Obtain the hint from information a manager really has before solving, without reference answers, benchmark comments, hidden tests or a future successful patch. Pair four isolated runs per task: ordinary packet; same-position length-matched generic comment; task-specific hint in comment syntax; identical hint as plain prose at the same position. Randomize order; do not let previous runs' edits or transcripts persist. Use plausible ordinary mix of easy and difficult held-out tasks. Count missing hints and failed hint selection, not only favorable routed cases. Include authoring/retrieval/verification cost in totals.

Advance the *hint* only if it beats both ordinary and generic controls on independently verified first-attempt full completion at a predeclared acceptable all-in cost, without regressions in preserved behavior. Claim a *format* advantage only if the identical-content syntax contrast also clears its predeclared paired uncertainty margin. Otherwise use prose if hints earn their cost, or no hint if evidence is insufficient. A positive oracle-only result is not sufficient. The [E11 backlog](https://github.com/That1Gunner560/BondaiHarness/blob/main/docs/experiments/backlog.md) already measures optional instruction cost; [#346](https://github.com/That1Gunner560/BondaiHarness/blob/main/sources/research/investigationIssue346.md) asks whether a missing work view earns its place. Neither isolates solution content from comment markers using the same advice.

researchStatus: experimentRequired
stopReason: Primary controlled design and negative controls verified; local transfer cannot be resolved by more reading.
budgetUsed: Two external retrievals (source abstract, one follow-up full-text methods read); no failed retrieval or retry. Estimated allowance 4,000 tokens; actual consumption unknown. Internal issue, backlog and adjacent report checks separate.
remainingWork: If separately authorized, preregister held-out cases, a practical cost ceiling and paired decision margins.
experimentProposals: E11 same-hint formatting and placebo comparison, proposed/unrun; no implementation or adoption.
followUpLeads: None.
allocationRequests: None.
