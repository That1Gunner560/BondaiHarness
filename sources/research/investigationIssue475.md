# Use statement dependencies when a symbol leaves the decisive evidence out

[High-priority lead #475](https://github.com/That1Gunner560/BondaiHarness/issues/475) · 2026-12-31 · Task261231194316 · Owner scout · Base `42edb41bb54b3b60f26ef313c35b8f56884bf6d5`

## Finding

Keep file and symbol lookup for finding a module, caller, public contract or test. Try a bounded statement slice when the right function is already known but the visible excerpt omits the condition or assignment responsible for behavior. A nearby assignment can be irrelevant if a later one replaces it on every path. Defer repository-wide statement indexing and structural reranking until each earns its cost separately.

## What GraphCoder measured

[GraphCoder, §§3–5](https://arxiv.org/html/2406.07003v1) builds a multigraph from a tree-sitter syntax tree. Vertices represent statements and predicates. Control flow describes possible next steps, control dependence identifies conditions governing execution, and a data edge links a definition to a use if at least one flow path reaches it without a replacement definition. This is possible influence, never proof that a given execution took that path.

Algorithm 1 walks backward through flow predecessors, adding their incoming control and data dependencies and retaining the induced graph. The study used five flow hops and a nominal twenty-statement bound. The index pairs each statement's graph slice with surrounding code. For completion it appends a placeholder after the prefix and slices from there. Token-set Jaccard similarity shortlists comparable slices. Greedy vertex alignment approximates subgraph edit distance. Vertex and edge mismatch or deletion costs decay with hop distance, using 0.1 raised to that distance in the study. At most ten snippets share half the prompt. The algorithm retrieves analogous examples for a missing next statement. A repair agent may instead need the actual upstream guard.

[Results and Table 4](https://arxiv.org/pdf/2406.07003) cover 8,000 completions across 20 Python and Java repositories and five models. The authors report average exact-match gains of 6.06 points for code and 6.23 for identifiers against their retrieval baselines. Mean retrieval took 1.0753 s (1.0424 coarse, 0.0329 fine) versus 4.7290 s for vanilla sliding windows. Reported storage was 102.4 versus 159.4 MB. Fewer indexed entries account for part of the saving. The timings cover tokenization and search. They give no usable cold-build or incremental-edit estimate for Bonsai. Neither the baselines nor the outcome establish a benefit over a symbol index for verified repairs.

## Proposed bounded extension

Start from a selected symbol and an observed use, failing line or edit span. Build a function-local slice keyed by revision, parser version, symbol and span. Return exact source ranges and typed edges, including alternative reaching definitions at joins. Charge all ranges and annotations to the same token cap. Explicitly mark omitted parents. Stop at calls and retain the callee contract through symbol lookup. Reflection, alias mutation, dynamic dispatch, incomplete syntax and exceptional flow can hide dependencies. Fall back to broader source or tests when uncertain. Invalidate the enclosing function after edits, rebuild affected bindings on signature or import changes and drop stale offsets before serving.

## Matched check

Use four fixtures with premarked required spans. Include a far guard with a distractor, a branch join with two live definitions and one killed definition, a cross-file callback and a simple API lookup. Hold the candidate files, query and serialized budget fixed. Compare file excerpts, symbol windows and on-demand slices. Add structural reranking only as a separate arm. Check full evidence coverage, false dependencies, token displacement, cold build, warm lookup, update latency and stale reads after changing one guard. Reject expansion if ordinary lookup regresses or distant evidence still fails to fit. This isolates granularity from #474 ranking and #147 invalidation.

## Research handoff

researchStatus: experimentRequired

stopReason: The scoped comparison is specified. Transfer to Bonsai requires local evidence. The external read cap was reached. The follow-up round was used.

budgetUsed: Owner scout, 4,000 estimated research tokens allowed. Actual tokens and ceiling status unknown. External reads 4/4 including repeats and failed attempts, follow-up rounds 1/1. Earlier discovery usage recorded separately in the issue.

remainingWork: Pin a supported parser and fixtures, measure cold construction and incremental updates, and verify any gain against a symbol baseline.

experimentProposals: [Experiment E22/E08](../../docs/experiments/backlog.md#e22e08--research-lead-475) — proposed and unrun. A pinned baseline and separate authorization are required.

followUpLeads: None.

allocationRequests: None.
