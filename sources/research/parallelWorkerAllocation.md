# E06 — Selective parallel worker allocation

**Investigation.** When is overlapping independent research/verification actually faster than sequential dispatch, after accounting for duplicated work and integration? Existing experiment is proposed/unrun; do not make concurrency a default merely because more workers exist.

## Evidence

[Li et al., When Sub-Agents Work in Parallel](https://arxiv.org/html/2610.10263v1), October 2026, compared native concurrency enabled/disabled for Codex, Claude Code and Kimi across 354 tasks, 2,124 runs, five benchmarks. Same backbone/prompt/environment and task time caps, not equal pooled tokens. Runtime increased in 14 of 15 agent/benchmark combinations. Among 366 both-mode successes, 102 (27.9%) completed faster concurrently; 46 (12.6%) were at least 20% faster. Long-horizon LoopsBench benefited in certain configurations, while simpler or interdependent tasks sometimes suffered accuracy declines. Observed failures include duplicate exploration, stale verification and conflicts. This does not estimate the causal effect of two independent read-only specialists with one writer; sample/task-family and one-run stochasticity limit transfer.

## Proposed local comparison (E06)

First pre-register independently actionable questions whose evidence paths and inputs do not depend on each other's results, and a negative control with a shared interface dependency. Use the same two read-only roles/questions, model/effort, writer, revision, evaluator, total pooled resource budget and acceptance checks. Compare dispatching those identical roles sequentially versus overlapped; an optional single-reader strategy is a separate baseline rather than conflating worker count and parallel timing. Each reader produces source-pinned concise observations; one writer owns edits. Count dispatch, duplicate reads, waiting, synthesis, reconciliation, review, failed attempts, actual elapsed time to verified result, human effort and retained earlier functionality. Include unknown resource usage rather than treating it as zero. Do not compare only tasks both modes happen to solve; keep failures in denominator.

Evidence-based policy: overlap only distinct ready questions with a credible benefit, no concurrent write conflict and enough time to integrate. Otherwise sequential dispatch is the safer default. Expand only when matched local evidence shows reproducible improvement under equal total resources. Do not add a general allocator application until workload-frequency and recovery evidence justify it.

researchStatus: experimentRequired
stopReason: External evidence rejects unconditional parallelism; exact read-only-reader comparison remains local and unrun.
budgetUsed: deep review of one primary paper shared across prior research pass; cumulative token/source-read/round counts unknown; one additional arXiv metadata check in this staging pass, no claim of exact budget remaining. No live inference.
remainingWork: Resolve Q001 and pin task/evaluator, resources and matched comparison; separate approval before running.
experimentProposals: E06 (existing proposed/unrun entry in docs/experiments/backlog.md).
followUpLeads: none.
allocationRequests: none (local trial required, not further external research).
