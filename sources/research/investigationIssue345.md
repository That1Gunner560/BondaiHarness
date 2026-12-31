# #345: Count the correct patches a wider portfolio loses, not just the ones it finds

Task261231033155 · normal-priority external methods review. No local trial or adoption.

**Decision.** Diversify a workflow pool only if the *selected* verified output improves after charging generation, selection and verification. Preserve the incumbent patch unchanged. Fork any requested revision; a challenge is a reason to check, not evidence that the incumbent failed. Explicitly distinguish an intentional replay of an earlier model draw from a request for a new draw.

**Prior scope.** [#71](https://github.com/That1Gunner560/BondaiHarness/issues/71) already compares branching with continuation and calls for measuring oracle coverage and imperfect verification. This refinement pairs each wider pool with its nested incumbent pool: expose selection losses on tasks the smaller pool already solved. It separately checks that repeats represent the intended draws and that prose criticism cannot silently replace the retained candidate.

| External method | What is supported | Transfer boundary / control |
|---|---|---|
| [Abdolmaleki, Jasin & Wang, workflow portfolios under imperfect selection](https://arxiv.org/abs/2609.18126) | Multiple workflow types can cover different cases but also introduce convincing wrong answers. Authors report positive but varying held-out selector gains on dialogue and QA datasets; generating additional workflows gave no extra gain on one dataset. | Not a coding-agent result. Compare diversity with an equally funded homogeneous pool, not just the smaller incumbent. Preserve the nested-pool comparison to identify gained and lost cases on exactly the same tasks. |
| [Dai et al., statistical-independence-aware caching](https://arxiv.org/abs/2511.22118) | Mnimi attaches independence requirements to model-response references; a specification-repair case study illustrates the distinction between replay and sampling. | In an evaluation manifest distinguish replay of draw A from a draw required to be distinct from A. Detect aliases by provider-call lineage, not text equality: independent draws can produce the same string. Distinct calls alone do not establish independent correctness across related workflows. If provenance is missing, label draws unknown. |
| [FlipFlop experiment](https://arxiv.org/abs/2311.08596) | A content-free challenge induced answer switches and lower aggregate accuracy on classification tasks. | This is behavioral precedent, not measured damage to verified code. Freeze an incumbent and independently label the challenger's evidence; distinguish a correct artifact damaged after unsupported criticism from a wrong artifact repaired after valid criticism. Do not equate passing an incomplete suite with true correctness. |

**Proposed E36/#71 companion, unrun.** Freeze held-out tasks, incumbent candidates, environment, selector and independent behavioral adjudication. Compare incumbent alone, same-workflow repeats and a diversified pool at the same total budget for the latter two, randomizing presentation and masking generator identity. Score the frozen outputs before and after selection; record newly covered tasks, previously solved tasks lost, selector misses among covered tasks, final verified success and full cost. Cross deliberate replay versus distinct-draw references as a fixture with known call lineage. For an independently labeled subset, compare no challenge, unsupported error assertion and genuine failing witness on identical incumbents; protect the original and track paired regressions as well as repairs. Wider portfolios merit further evaluation only if gains survive actual selection and matched cost without unacceptable losses under a predeclared margin. Cache provenance and a conservative incumbent policy can be useful even if diversification fails.

researchStatus: experimentRequired
stopReason: External evidence supports a bounded comparison, not a local efficacy conclusion.
budgetUsed: Three external retrieval requests (two specified abstracts and one follow-up search); internal issue and adjacent report checked separately. Estimated ceiling 4,000 tokens; actual usage unknown.
remainingWork: Obtain authorized local candidate pools, independently labeled incumbents and draw lineage; no trial run.
experimentProposals: E36/#71 nested and budget-matched portfolio comparisons with paired incumbent losses, draw-identity checks and unsupported-versus-valid challenge controls; proposed/unrun.
followUpLeads: None requested.
allocationRequests: None.
