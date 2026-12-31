# Make task-seeded ranking explainable within a hard context budget

[High-priority lead #474](https://github.com/That1Gunner560/BondaiHarness/issues/474) · 2026-12-31 · Task261231194316 · Owner scout · Base `42edb41bb54b3b60f26ef313c35b8f56884bf6d5`

## Finding

Personalized PageRank (PPR) is a useful candidate when a named entry point leads indirectly to supporting definitions. Defer a default change. The first decision is whether propagation adds evidence beyond exactly the same seed search and one-hop expansion. A disconnected contract cannot be found by walking from the entry point alone.

## Documented comparators

[CodeGraph](https://github.com/alextm0/codegraph) describes Python entities indexed in Neo4j. Its [design decisions](https://github.com/alextm0/codegraph/blob/main/DECISIONS.md) distinguish candidate signals (entity 0.6, BM25 0.3, issue path 0.2) from equal restart mass per selected seed. Those coefficients are signal weights, not probabilities. Call resolution checks import, local file and unique global matches, omitting unresolved ambiguous calls. The documented undirected projection combines calls, imports, containment and inheritance with unit base weights and describes pre-projection hub discounting by reciprocal log base two of incoming degree plus two.

The [interface notes](https://github.com/alextm0/codegraph/blob/main/AGENTS.md) expose seeds, last index time, locations, source, scores and optional explanations. The documented settings include 0.70 damping, 30 results and 6,000 tokens. The authors report 74% recall at ten from their evaluation. These are moving branch documents. The exact build, effective projection weights, seed cutoff, path attribution, token accounting and result were not independently verified. [Aider](https://aider.chat/docs/repomap.html) instead ranks dependencies between files for a map of useful definitions and signatures. Its adjustable map size can expand with chat state. Comparing those defaults would confound representation, ranking and budget.

## Proposed selector for Bonsai

1. Pin revision, authorization, task, tokenizer and index generation. Reserve mandatory instructions, named contracts and explicit test evidence before ranking. If those alone overflow, report the missing items and stop packing. Reject stale chunks. Look up qualified paths and symbols first, then lexical matches. Record all signals. Retain bounded alternatives for homonyms and never manufacture a call edge to break a tie.
2. Compare the same deduplicated seeds across arms. For the PPR arm use uniform seed vector `s`, normalized outgoing transitions `P`, and iterate `q' = (1-a)s + a Pᵀq` with dangling rows reset to `s`. Start at 0.70, cap iterations and work, and log residual and truncation. Record direction and type on every traversed edge. Hold the projection fixed before separately testing hub discounting. Fall back to direct retrieval on empty seeds, stale graph or timeout.
3. Keep a lexical lane across components. Merge duplicates and pack whole spans or labeled signatures in stable rank order, counting metadata, paths and separators in the serialized total. Report any omitted prerequisite. Emit revision, seed provenance, score, a reproducible path with edge locations or a direct-hit reason, and packed cost. A path explains reachability. Many walks contribute to the score.

## Smallest useful comparison

At one fixed cap, replay a unique symbol with a two-hop helper, a duplicate name beside a utility hub, a task without symbols and a disconnected configuration requirement. Pin required source spans before retrieval. Compare direct search, one hop and PPR with identical fallback, packing and mandatory inputs. Include a file-map control rendered to the same cap. Score all-required coverage, irrelevant tokens, ambiguous links, trace validity, overflows, index cost and latency per case. Require extra coverage over the cheaper arms with valid traces and no mandatory loss before expanding. Leave general navigation and graph building with #47, #199 and #155.

## Research handoff

researchStatus: experimentRequired

stopReason: The scoped comparison is specified. Transfer to Bonsai requires local evidence. The external read cap was reached. The follow-up round was used.

budgetUsed: Owner scout, 4,000 estimated research tokens allowed. Actual tokens and ceiling status unknown. External reads 4/4 including repeats and failed attempts, follow-up rounds 1/1. Earlier discovery usage recorded separately in the issue.

remainingWork: Pin the graph implementation and verify effective edges, seed resolution, trace semantics and cost at equal budgets.

experimentProposals: [Experiment E22/E08](../../docs/experiments/backlog.md#e22e08--research-lead-474) — proposed and unrun. A pinned baseline and separate authorization are required.

followUpLeads: None.

allocationRequests: None.
