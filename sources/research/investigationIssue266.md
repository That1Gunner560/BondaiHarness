# #266: Check the premise before the worker and critic inherit it

Task261231030333 · Normal priority · Research only.

**Decision to test.** Before handing the same issue description to both roles, isolate the small number of factual premises that would change the plan if false. Ask a neutral question about each, not a request to confirm the claim. Example: ask “Which component owns this registered command at revision R?” rather than “Does module A still own it?” Give the checker the task-relevant identifiers and revision, but not the proposed owner, worker rationale or expected answer. Match its observation to the premise only afterward. The distinction is between two agents agreeing and one of them observing evidence that can actually contradict the shared input.

**Source and boundary.** [Qin et al., TMLR, premise verification](https://arxiv.org/html/2504.06438v2) decompose a query and retrieve evidence before answer generation. They address knowledge-graph factual questions, not incomplete worktrees, user intent or permission. Generic suspicion can harm correct-premise responses; do not impose a universal veto. [Dhuliawala et al., Chain-of-Verification](https://aclanthology.org/2024.findings-acl.212/) separate answers to verification questions from the initial answer; their evidence is factual QA and text, not independent repository authority. Moving this separation *before planning*, while supplying an authoritative observable, is a Bonsai hypothesis. The scout's Gray PDF could not be retrieved; an advantage in lookup cost over recall is **not established**.

**Runtime contract and applicability.**
- A directly observable fact, such as the active registration in a specified checkout: record claim, deciding neutral question, revision, authority, exact observation and supported/contradicted/unknown state. A pinned source file can establish a declaration; it does not establish runtime activation. Contradiction prompts replanning, not alteration of the user's requested goal.
- A current-worktree or runtime fact: require the actual workspace/build/profile observation, not merely the committed snapshot, cached search result or worker's paraphrase. A connector with only committed files can answer only the committed-source question. Text-only contexts without a versioned fact source should keep it unknown. A missing hit in a partial search is not disproof. The checker may change its interpretation on seeing the other account, but retain its first observation separately.
- Subjective requirements and ambiguous desired behavior are outside this check. Two prompts reading the same stale snapshot, or neutrally phrased questions that silently preserve a wrong entity mapping, remain correlated. The candidate disagrees only on factual premises, not on valid authority.

**Distinct from prior work.** [#57](https://github.com/That1Gunner560/BondaiHarness/issues/57) qualifies a tool result/effect; [#77](https://github.com/That1Gunner560/BondaiHarness/issues/77) studies evidence visibility across workers. Here the failure occurs before either plans or interprets a tool result: both inherit a plausible but wrong starting relation.

**Proposed local comparison, unrun.** Freeze matched fixtures with (a) a moved command whose old owner still appears in docs, (b) the identical template with a correct owner, (c) incomplete registration/unsupported runtime so the answer is genuinely unknown. Have a fixture author label truth independently. Compare unchanged worker+critic, shared cited lookup, then the same lookup budget with a neutral draft-blind checker and delayed comparison. Hold revision, tools, permissions and caps constant; a checker may abstain. Measure wrong-premise agreement that survives review, correct plans needlessly diverted, unknowns falsely resolved, task success and added latency/tokens including failed lookups. Prefer the cheaper shared lookup unless the independent step reduces surviving errors while retaining correct-case performance at a prespecified tolerable incremental cost.

researchStatus: experimentRequired
stopReason: External methods support a specific comparison but not its Bonsai benefit or cost.
budgetUsed: 4 external retrievals over an initial pair and one follow-up pair: Gray PDF failed, Qin abstract and full text both counted, CoVe primary publication retrieved. Internal issue #266 and reports #57/#77 read separately. Estimated ceiling 4,000 tokens; actual usage unknown.
remainingWork: Confirm which backends can bind authority to the actual workspace, then independently authorize any local fixtures.
experimentProposals: Refine the pre-action evidence/verification comparison with matched true, false and unknown premises; unrun.
followUpLeads: None proposed.
allocationRequests: None.
