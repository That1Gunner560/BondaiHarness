# Measure whether another step helps from the same starting point

[High-priority lead #182](https://github.com/That1Gunner560/BondaiHarness/issues/182) · 2026-12-31 · Task261231194316 · Owner scout · Base `42edb41bb54b3b60f26ef313c35b8f56884bf6d5`

**Decision.** Estimate how often additional work rescues a wrong answer and how often it damages a correct one. Separately test whether prior cache activity changes observable results for the same request. Combining those questions would make a faster or different response hard to explain.

[A Full-Ledger Counterfactual Audit of Adaptive Reasoning](https://arxiv.org/abs/2611.22778) compares immediate answers and fixed continuations from a shared prefix. In its math experiments, detecting current errors was easier than predicting the additional value of continuing. The results concern those models and tasks. [OpenAI's prompt caching guide](https://developers.openai.com/api/docs/guides/prompt-caching) describes prefix reuse, observable cached input and routing controls that do not guarantee a hit. The [cache-history pointer](https://arxiv.org/abs/2610.05833) could not be accessed. There is no verified cache-induced quality effect here.

## A. Continuation decision · E01

Freeze an authorized, externally reconstructible state before the decision. Pin the task revision, visible messages, tools, evidence, environment, model configuration and available budget. A repeated visible prompt on a hosted route does not establish identical internal reasoning. Where a true fork is unavailable, call the comparison a matched restart.

1. From each state produce an immediate answer and independent continuations with a fixed additional allowance. Use the same answer procedure and independent evaluator. Replicate the immediate arm to measure ordinary variation. Keep effects isolated.
2. Record wrong→correct, correct→wrong, unchanged correct and unchanged wrong. Report conditional rescue and damage rates with their own denominators. On a matched panel, net change in pass rate is the number of rescues minus the number of losses divided by all paired cases. Preserve severity and protected regressions separately.
3. Compare always stopping, always continuing, random continuation at matched spend, and continuation based only on predicted current error. A new selector must beat that last control on held-out task families. Never select the best sampled answer using the evaluation key.
4. Charge the decision model, unsuccessful continuations, checking, retries and extra context. Keep offline research cost separate from the cost the chosen policy would incur per task.

## B. Cache-history check · E06

Compare randomized histories with an identical final request. Use an isolated cold start, deliberate matching-prefix priming and equally costly unrelated priming where the backend permits isolation. Include repeated identical-history controls. Keep the prime out of the final conversation. Match model, instruction bytes, ordering, tools, image settings and budget. Compare within blocks of task and time.

Record assigned condition, actual read and write evidence when exposed, response quality, tool decisions, latency and all priming costs. Compare assignment groups first. A post-hoc split by observed hits can select different backends or loads. Unknown state, hidden routing or a shared namespace prevents a clean cache-only claim. A fresh conversation alone cannot certify a cold cache.

Extend #26, #165 and #172. Prioritize the continuation comparison because it can inform a host decision even without cache control. Hold automatic continuation if the benefit vanishes after charging the selector or if protected behavior deteriorates.

## Research handoff

researchStatus: experimentRequired

stopReason: The scoped comparison is specified. Transfer to Bonsai requires local evidence. The follow-up round was used.

budgetUsed: Owner scout, 4,000 estimated research tokens allowed. Actual tokens and ceiling status unknown. External reads 3/4 including repeats and failed attempts, follow-up rounds 1/1. Earlier discovery usage recorded separately in the issue.

remainingWork: Verify fork fidelity, independent answer scoring and whether cache exposure can be isolated. Estimate full incremental cost before selecting a policy.

experimentProposals: [Experiment E01/E06](../../docs/experiments/backlog.md#e01e06--research-lead-182) — proposed and unrun. A pinned baseline and separate authorization are required.

followUpLeads: None.

allocationRequests: None.
