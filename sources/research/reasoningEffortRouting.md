# E01 — Reasoning effort by decision type

**Investigation.** Is a lower or higher reasoning setting useful at a particular kind of development decision, once we count the costs of repairs and preserve earlier verified behavior? The existing experiment is proposed, not run. Compare one supported effort change at a known checkpoint rather than using an automatic escalation rule.

## Evidence

- Sun et al., [What Effort Level Should I Choose? On the Economics of Reasoning Effort in LLM Agents](https://arxiv.org/html/2610.34491v1), October 2026. Eight models, four benchmark settings; evaluated 89 Terminal-Bench tasks and 44 SWE-bench Pro cases (four in each of eleven repositories). Agentic evaluations typically use one trajectory per setting. Higher evaluated effort sometimes loses tasks solved with lower effort; on consistently solved SWE-bench Pro tasks one model's cost ratio was 4.54. A recorded-run ladder reported a median 15.5% reduction in modeled cost over fixed top effort under corrected SWE-bench Pro conditions. This is not a controlled live within-checkpoint causal result or proof of subscription savings. The highest proprietary effort setting was excluded in some comparisons.
- [ARES](https://arxiv.org/html/2603.07915v1), March 2026. A trained step-level router changed reasoning effort during tool interaction. On gpt-oss-20b WebArena, observed success 46.5% versus fixed high 45.0%, with fewer recorded reasoning tokens. Other tasks were mixed; domain-specific labels and training mean there is no validated coding-router transfer.

## Proposed local test (E01)

Classify decision before knowing the outcome: routine bounded reversible implementation; unknown causal diagnosis; or planning an interface/dependency. At matched independent checkpoints use the same starting tree, requirements, evidence, model, tools, instructions, checks and remaining pooled resource cap. Randomize default effort vs one supported alternative on that decision only; restore same downstream policy. If settings only work at session boundary, compare fresh sessions and label the different method. Record cost of classification and all later repairs, time to independent verification, retained behavior during a later change, unknown usage and human interventions. Do not infer precise plan allowance from modeled API costs. A hard or external policy hold is not a reasoning difficulty label.

Start with a small exploratory run only after baseline and appropriate authorization; no claim of inference from tiny samples. Require retained quality and no critical violations before promoting any policy. If cost savings disappear after downstream repair, retain default. Test any promising category on unseen tasks and report uncertainty.

researchStatus: experimentRequired
stopReason: Literature identifies plausible tradeoffs and essential controls; project-specific comparison requires local evidence.
budgetUsed: deep review of two primary papers shared across a prior multi-agent research pass; cumulative exact tokens/source-read/round counts unavailable; two additional arXiv metadata checks in this staging pass, no token limit claim. No new live inference.
remainingWork: Pin Q001 baseline, establish which effort controls are supported and a matched independent evaluator; execute only after specific authorization.
experimentProposals: E01 (already proposed, unrun in docs/experiments/backlog.md).
followUpLeads: none.
allocationRequests: none (local trial, not additional literature, is needed).
